#!/usr/bin/env python3
"""Create a private GitHub repo via Git Credential Manager + GitHub REST API and push main."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from typing import Any

REPO_CANDIDATES = ("vm-provider-recon", "vm-provider-recon-20261216")
DESC = "Kreko VM/cloud provider screening & bundle-verified recon registry (CPU-only)"
RAW_VERIFY_PATHS = (
    "README.md",
    "STATE.md",
    "recon/20261217.jsonl",
    "recon/20261216.jsonl",
    "reports/mass-recon-20261217.md",
    "reports/bundle-unpack-20261216.md",
)


def get_token(env: dict[str, str]) -> str:
    proc = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\nusername=0xKreko\n\n",
        capture_output=True,
        text=True,
        env=env,
        timeout=15,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"git credential fill failed (code {proc.returncode})")
    for line in proc.stdout.splitlines():
        if line.startswith("password="):
            tok = line.split("=", 1)[1].strip()
            if tok:
                return tok
    raise RuntimeError("No password/token returned by git credential fill")


def gh_api(method: str, path: str, token: str, payload: dict[str, Any] | None = None) -> tuple[int, dict[str, Any], dict[str, str]]:
    url = f"https://api.github.com{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "KrekoReconSync/1.0",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            hdrs = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status, body, hdrs
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            err_body = json.loads(raw)
        except Exception:
            err_body = {"message": raw[:300]}
        hdrs = {k.lower(): v for k, v in exc.headers.items()}
        return exc.code, err_body, hdrs


def run_git(args: list[str], env: dict[str, str]) -> str:
    proc = subprocess.run(["git", *args], capture_output=True, text=True, env=env, timeout=60)
    if proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {(proc.stderr or proc.stdout).strip()[:300]}")
    return proc.stdout.strip()


def verify_public_raw(owner: str, repo: str, branch: str = "main") -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for rel in RAW_VERIFY_PATHS:
        url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{rel}"
        req = urllib.request.Request(url, headers={"User-Agent": "KrekoReconVerify/1.0"}, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = resp.read()
                results.append({"url": url, "status": resp.status, "bytes": len(data)})
        except urllib.error.HTTPError as exc:
            results.append({"url": url, "status": exc.code, "bytes": 0})
        except Exception as exc:
            results.append({"url": url, "status": None, "error": str(exc)})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync recon repo with GitHub")
    parser.add_argument("--make-public", action="store_true", help="Switch 0xKreko/vm-provider-recon to public and verify raw URLs")
    args = parser.parse_args()

    env = {**os.environ, "GCM_INTERACTIVE": "never", "GIT_TERMINAL_PROMPT": "0"}
    token = get_token(env)

    st, user_info, user_hdrs = gh_api("GET", "/user", token)
    if st != 200 or not user_info.get("login"):
        print(json.dumps({"ok": False, "error": f"GET /user failed HTTP {st}", "detail": user_info.get("message")}))
        return 1
    login = user_info["login"]
    scopes = user_hdrs.get("x-oauth-scopes", "fine-grained/unknown")

    if args.make_public:
        repo_name = "vm-provider-recon"
        pst, pdata, _ = gh_api("PATCH", f"/repos/{login}/{repo_name}", token, {"private": False})
        if pst != 200:
            print(json.dumps({"ok": False, "error": f"PATCH visibility failed HTTP {pst}", "detail": pdata.get("message")}))
            return 1
        raw_checks = verify_public_raw(login, repo_name, "main")
        all_ok = pdata.get("private") is False and all(r.get("status") == 200 for r in raw_checks)
        print(json.dumps({
            "ok": all_ok,
            "repo": pdata.get("full_name"),
            "private": pdata.get("private"),
            "visibility": pdata.get("visibility"),
            "html_url": pdata.get("html_url"),
            "raw_checks": raw_checks,
        }, indent=2))
        return 0 if all_ok else 1

    chosen_repo = None
    repo_meta: dict[str, Any] = {}
    for candidate in REPO_CANDIDATES:
        rst, rdata, _ = gh_api("GET", f"/repos/{login}/{candidate}", token)
        if rst == 404:
            cst, cdata, _ = gh_api(
                "POST",
                "/user/repos",
                token,
                {"name": candidate, "description": DESC, "private": True, "auto_init": False},
            )
            if cst not in (200, 201):
                print(json.dumps({"ok": False, "error": f"POST /user/repos failed HTTP {cst}", "detail": cdata.get("message")}))
                return 1
            chosen_repo = candidate
            repo_meta = cdata
            break
        elif rst == 200 and rdata.get("private") is True and rdata.get("size", 1) == 0:
            chosen_repo = candidate
            repo_meta = rdata
            break

    if not chosen_repo:
        print(json.dumps({"ok": False, "error": "No available repo name among candidates"}))
        return 1

    remote_url = f"https://github.com/{login}/{chosen_repo}.git"
    remotes = run_git(["remote"], env).splitlines()
    if "origin" in remotes:
        run_git(["remote", "set-url", "origin", remote_url], env)
    else:
        run_git(["remote", "add", "origin", remote_url], env)

    run_git(["push", "-u", "origin", "main"], env)
    local_sha = run_git(["rev-parse", "HEAD"], env)

    vst, vdata, _ = gh_api("GET", f"/repos/{login}/{chosen_repo}", token)
    cst, cdata, _ = gh_api("GET", f"/repos/{login}/{chosen_repo}/commits/main", token)
    remote_sha = cdata.get("sha") if cst == 200 else None

    print(json.dumps({
        "ok": vst == 200 and vdata.get("private") is True and remote_sha == local_sha,
        "owner": login,
        "repo": vdata.get("full_name", f"{login}/{chosen_repo}"),
        "private": vdata.get("private"),
        "html_url": vdata.get("html_url", repo_meta.get("html_url")),
        "branch": "main",
        "local_head": local_sha,
        "remote_head": remote_sha,
        "oauth_scopes": scopes,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

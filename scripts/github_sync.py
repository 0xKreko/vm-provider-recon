#!/usr/bin/env python3
"""Create a private GitHub repo via Git Credential Manager + GitHub REST API and push main."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from typing import Any

REPO_CANDIDATES = ("vm-provider-recon", "vm-provider-recon-20261216")
DESC = "Kreko VM/cloud provider screening & bundle-verified recon registry (CPU-only)"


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


def main() -> int:
    env = {**os.environ, "GCM_INTERACTIVE": "never", "GIT_TERMINAL_PROMPT": "0"}
    token = get_token(env)

    st, user_info, user_hdrs = gh_api("GET", "/user", token)
    if st != 200 or not user_info.get("login"):
        print(json.dumps({"ok": False, "error": f"GET /user failed HTTP {st}", "detail": user_info.get("message")}))
        return 1
    login = user_info["login"]
    scopes = user_hdrs.get("x-oauth-scopes", "fine-grained/unknown")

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

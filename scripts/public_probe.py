#!/usr/bin/env python3
"""Read-only public technical recon probe (HTTP TTFB, well-known/llms/openapi, DNS, TLS, RDAP)."""

from __future__ import annotations

import argparse
import json
import re
import socket
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse

USER_AGENT = "KrekoPublicRecon/1.0 (+read-only)"
TIMEOUT_SEC = 8.0


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "provider"


def registrable_domain(host: str) -> str:
    parts = [p for p in host.lower().split(".") if p]
    if len(parts) <= 2:
        return ".".join(parts)
    # Simple heuristic for common ccSLDs like .co.uk, .com.au
    if len(parts[-1]) == 2 and parts[-2] in {"co", "com", "org", "net", "io"} and len(parts) >= 3:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def http_get(url: str, max_bytes: int = 32768) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT}, method="GET")
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SEC) as resp:
            chunk = resp.read(max_bytes)
            ttfb_ms = round((time.perf_counter() - t0) * 1000, 1)
            return {
                "status": resp.status,
                "ttfb_ms": ttfb_ms,
                "content_type": resp.headers.get("Content-Type", ""),
                "final_url": resp.geturl(),
                "body": chunk.decode("utf-8", errors="replace"),
            }
    except urllib.error.HTTPError as exc:
        ttfb_ms = round((time.perf_counter() - t0) * 1000, 1)
        return {"status": exc.code, "ttfb_ms": ttfb_ms, "error": f"HTTP {exc.code}"}
    except Exception as exc:
        return {"status": None, "ttfb_ms": None, "error": str(exc)}


def dns_lookup(host: str) -> list[str]:
    try:
        infos = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
        ips = sorted({item[4][0] for item in infos})
        return ips[:6]
    except Exception as exc:
        return [f"error:{exc}"]


def tls_info(host: str) -> dict[str, Any]:
    ctx = ssl.create_default_context()
    try:
        with socket.create_connection((host, 443), timeout=TIMEOUT_SEC) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert() or {}
                issuer = dict(x[0] for x in cert.get("issuer", ()))
                return {
                    "issuer_o": issuer.get("organizationName") or issuer.get("commonName") or "unknown",
                    "not_before": cert.get("notBefore", "unknown"),
                    "not_after": cert.get("notAfter", "unknown"),
                }
    except Exception as exc:
        return {"error": str(exc)}


def rdap_registration(domain: str) -> str:
    res = http_get(f"https://rdap.org/domain/{domain}", max_bytes=65536)
    if res.get("status") != 200:
        return f"unknown ({res.get('error', res.get('status'))})"
    try:
        data = json.loads(res["body"])
        for ev in data.get("events", []):
            if ev.get("eventAction") == "registration":
                return ev.get("eventDate", "unknown")
    except Exception:
        pass
    return "unknown"


def probe_one(provider: str, url: str, out_dir: Path, date_str: str) -> dict[str, Any]:
    parsed = urlparse(url)
    host = parsed.hostname or ""
    base = f"{parsed.scheme or 'https'}://{host}"
    main_res = http_get(url, max_bytes=8192)

    endpoints: dict[str, Any] = {}
    slug = slugify(provider)
    for ep in ("/.well-known/", "/openapi.json", "/llms.txt", "/sitemap.xml"):
        ep_res = http_get(urljoin(base, ep), max_bytes=65536 if ep == "/llms.txt" else 4096)
        endpoints[ep] = {
            "status": ep_res.get("status"),
            "content_type": ep_res.get("content_type", ""),
        }
        if ep == "/llms.txt" and ep_res.get("status") == 200 and "text" in ep_res.get("content_type", "").lower():
            p_dir = out_dir / slug
            p_dir.mkdir(parents=True, exist_ok=True)
            (p_dir / f"llms-{date_str}.md").write_text(ep_res.get("body", ""), encoding="utf-8")
            endpoints[ep]["saved"] = str(p_dir / f"llms-{date_str}.md")

    dom = registrable_domain(host)
    return {
        "provider": provider,
        "url": url,
        "host": host,
        "http_status": main_res.get("status"),
        "ttfb_ms": main_res.get("ttfb_ms"),
        "error": main_res.get("error"),
        "dns_ips": dns_lookup(host),
        "tls": tls_info(host),
        "rdap_registered": rdap_registration(dom),
        "endpoints": endpoints,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Public technical recon probe")
    parser.add_argument("--input", required=True, help="JSON file with list of {provider, url}")
    parser.add_argument("--out-dir", default="providers", help="Output directory for probe & llms snapshots")
    parser.add_argument("--date", default="20261216", help="YYYYMMDD date tag")
    args = parser.parse_args()

    targets = json.loads(Path(args.input).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    results = [probe_one(t["provider"], t["url"], out_dir, args.date) for t in targets]
    out_file = out_dir / f"probe-{args.date}.json"
    out_file.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

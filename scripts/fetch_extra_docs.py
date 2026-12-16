#!/usr/bin/env python3
"""Fetch specific official pricing/limit .md docs discovered from llms.txt."""

import gzip
import urllib.request
import zlib
from pathlib import Path

DOCS = [
    ("e2b", "billing.md", "https://docs.e2b.dev/billing.md"),
    ("blaxel", "quotas.md", "https://docs.blaxel.ai/Security/Quotas.md"),
    ("blaxel", "sandbox-limits.md", "https://docs.blaxel.ai/knowledge-base/troubleshooting/sandbox-limits-and-quota-exceeded-errors.md"),
    ("superserve", "quickstart.md", "https://docs.superserve.ai/quickstart.md"),
    ("superserve", "size.md", "https://docs.superserve.ai/sandbox/size.md"),
    ("superserve", "lifecycle.md", "https://docs.superserve.ai/sandbox/lifecycle.md"),
    ("runloop", "llms.txt", "https://docs.runloop.ai/llms.txt"),
]

for slug, fname, url in DOCS:
    out = Path("providers") / slug / "docs" / fname
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "KrekoBundleUnpack/1.0", "Accept-Encoding": "gzip, deflate"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = resp.read(2 * 1024 * 1024)
            enc = (resp.headers.get("Content-Encoding") or "").lower()
            if "gzip" in enc:
                raw = gzip.decompress(raw)
            elif "deflate" in enc:
                raw = zlib.decompress(raw)
            out.write_bytes(raw)
            print(f"OK {slug}/{fname}: {len(raw)} bytes")
    except Exception as exc:
        print(f"ERR {slug}/{fname}: {exc}")

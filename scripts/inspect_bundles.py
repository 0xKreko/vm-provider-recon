#!/usr/bin/env python3
"""Inspect unpacked bundle & docs outputs without assumptions."""

import json
import re
from pathlib import Path

ROOT = Path("providers")

def inspect_zode() -> None:
    print("================ ZODE ================")
    js_path = ROOT / "zode/bundle/chunks/assets_index-BQC4Kh9-.js"
    if js_path.exists():
        js = js_path.read_text(encoding="utf-8", errors="replace")
        apis = sorted(set(re.findall(r'"(/v1/[a-zA-Z0-9_/{}-]+)"', js)))
        print(f"[console.zode.dev] /v1/ API routes ({len(apis)}):", apis[:35])
        # Check for size/plan/limit strings in console bundle
        for kw in ("eu-central", "50 GB", "250 GB", "48 hour", "concurrent", "0.0175", "0.035", "no card", "kyc", "device"):
            cnt = js.lower().count(kw.lower())
            if cnt:
                print(f"  console.zode.dev contains {kw!r}: {cnt}x")

    llms_full = ROOT / "zode/docs/llms-full.txt"
    if llms_full.exists():
        txt = llms_full.read_text(encoding="utf-8", errors="replace")
        # Extract Pricing & Sandboxes sections if present
        for marker in ("Source: https://docs.zode.dev/pricing", "Source: https://docs.zode.dev/concepts/sandboxes"):
            idx = txt.find(marker)
            if idx != -1:
                print(f"\n--- {marker} ---")
                print(txt[idx:idx + 2200])

def inspect_all() -> None:
    for pdir in sorted(ROOT.iterdir()):
        if not pdir.is_dir():
            continue
        ex_path = pdir / "bundle/extracted.json"
        if not ex_path.exists():
            continue
        ex = json.loads(ex_path.read_text(encoding="utf-8"))
        print(f"\n================ {ex['provider']} ({ex['slug']}) ================")
        print("Pages:", ex["pages_fetched"])
        print("Docs:", ex["docs_saved"])
        print("Chunks count:", len([c for c in ex["chunks_downloaded"] if "bytes" in c]))
        for pe in ex.get("plain_text_excerpt", []):
            print(f"Plain excerpt ({pe['url']}): {pe['text'][:700]}")
        for d in ex.get("docs_saved", []):
            if "file" in d:
                dp = Path(d["file"])
                if dp.exists() and dp.stat().st_size < 60000:
                    content = dp.read_text(encoding="utf-8", errors="replace")
                    print(f"\n--- Doc {dp.name} ({len(content)} chars) ---")
                    print(content[:2500])

if __name__ == "__main__":
    inspect_zode()
    inspect_all()

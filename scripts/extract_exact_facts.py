#!/usr/bin/env python3
"""Deep local inspection of unpacked bundles and official docs (zero assumptions)."""

import json
import re
from pathlib import Path

ROOT = Path("providers")

def show_zode_details() -> None:
    print("================ ZODE DEEP CHECK ================")
    llms_full = ROOT / "zode/docs/llms-full.txt"
    if llms_full.exists():
        txt = llms_full.read_text(encoding="utf-8", errors="replace")
        for marker in (
            "Source: https://docs.zode.dev/pricing",
            "Source: https://docs.zode.dev/concepts/sandboxes",
            "Source: https://docs.zode.dev/concepts/spend-and-caps",
        ):
            idx = txt.find(marker)
            if idx != -1:
                next_src = txt.find("\nSource: https://", idx + len(marker))
                end = next_src if next_src != -1 and next_src - idx < 4500 else idx + 3500
                print(f"\n--- {marker} ---")
                print(txt[idx:end])

    p1 = ROOT / "zode/bundle/page_1.html"
    if p1.exists():
        h = p1.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"(Free|Pro|Team)[^<]{0,200}", h):
            s = re.sub(r"\s+", " ", m.group(0))
            if any(k in s.lower() for k in ("$10", "$20", "at once", "concurrent", "no card")):
                print("[zode.dev page_1]", s[:200])

def show_provider_bundle(slug: str) -> None:
    pdir = ROOT / slug
    print(f"\n================ {slug.upper()} ================")
    docs_dir = pdir / "docs"
    if docs_dir.exists():
        for f in sorted(docs_dir.iterdir()):
            if f.is_file() and f.name != "llms.txt":
                content = f.read_text(encoding="utf-8", errors="replace")
                print(f"--- doc: {f.name} ({len(content)} chars) ---")
                print(content[:3000])

    ex_path = pdir / "bundle/extracted.json"
    if ex_path.exists():
        ex = json.loads(ex_path.read_text(encoding="utf-8"))
        for cat in ("pricing", "specs", "limits", "card_kyc_auth"):
            hits = ex.get("extracted_matches", {}).get(cat, [])
            filtered = [
                h for h in hits
                if any(w in h["snippet"].lower() for w in ("$", "vcpu", "ram", "gb", "gib", "credit", "card", "concurrent", "free", "idle", "pause", "timeout"))
            ]
            if filtered:
                print(f"--- extracted[{cat}] (top 6 of {len(hits)}) ---")
                for h in filtered[:6]:
                    print(f"  [{h['source_file']}] {h['match']}: {h['snippet'][:220]}")

if __name__ == "__main__":
    show_zode_details()
    for s in ("runloop", "e2b", "blaxel", "superserve", "fly-io-sprites", "fossvps"):
        show_provider_bundle(s)

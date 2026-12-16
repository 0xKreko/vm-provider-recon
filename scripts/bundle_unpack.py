#!/usr/bin/env python3
"""Read-only official web bundle & docs unpacker (Python 3 stdlib only)."""

from __future__ import annotations

import argparse
import gzip
import html as html_lib
import json
import re
import urllib.error
import urllib.request
import zlib
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse

USER_AGENT = "KrekoBundleUnpack/1.0 (+read-only)"
TIMEOUT_SEC = 12.0
MAX_DOC_BYTES = 4 * 1024 * 1024
MAX_CHUNK_BYTES = 4 * 1024 * 1024
MAX_CHUNKS_PER_PAGE = 25

LEGAL_SKIP_TOKENS = ("/terms", "/tos", "/aup", "/privacy", "/legal")
THIRD_PARTY_SKIP_HOSTS = (
    "google-analytics.com",
    "googletagmanager.com",
    "posthog.com",
    "plausible.io",
    "intercom.io",
    "intercomcdn.com",
    "crisp.chat",
    "sentry.io",
    "cloudflareinsights.com",
    "js.stripe.com",
    "hotjar.com",
    "clarity.ms",
    "hs-scripts.com",
    "hubspot.com",
    "segment.com",
    "doubleclick.net",
)

PATTERNS: dict[str, re.Pattern[str]] = {
    "pricing": re.compile(
        r"(?:\$[0-9]+(?:\.[0-9]+)?|\bcredit\b|\bfree\b|\btrial\b|\bplan\b|\btier\b|per second|/hr\b|/hour\b|/mo\b|GB-month|GB/mo)",
        re.IGNORECASE,
    ),
    "specs": re.compile(
        r"(?:\bvcpu\b|\bvcore\b|\bcpu\b|\bram\b|\bmemory\b|\bdisk\b|\bstorage\b|\bnvme\b|\bssd\b|\brootfs\b|\bgib\b|\bgb\b|\bephemeral\b|\bpersistent\b)",
        re.IGNORECASE,
    ),
    "limits": re.compile(
        r"(?:\bconcurrent\b|max_[a-z0-9_]+|\blimit\b|\bquota\b|\btimeout\b|\bidle\b|\bsleep\b|\bhibernate\b|\bsuspend\b|\bpause\b|\bprune\b|\bttl\b|\begress\b|\bbandwidth\b|\btransfer\b)",
        re.IGNORECASE,
    ),
    "card_kyc_auth": re.compile(
        r"(?:credit card|no card|card required|payment method|\bbilling\b|\bkyc\b|\bverify\b|\bpasskey\b|\boauth\b|\bdevice\b|\bgithub\b|\bdiscord\b|\bregion\b|\beu-[a-z0-9-]+|\bus-[a-z0-9-]+)",
        re.IGNORECASE,
    ),
    "api_endpoints": re.compile(
        r"(?:https?://api\.[^\s\"'<>`]+|/v[0-9]+/[a-zA-Z0-9_/-]+|/api/[a-zA-Z0-9_/-]+|wss?://[^\s\"'<>`]+)"
    ),
}


def is_legal_url(url: str) -> bool:
    path = (urlparse(url).path or "").lower()
    return any(tok in path for tok in LEGAL_SKIP_TOKENS)


def is_third_party_tracker(url: str) -> bool:
    host = (urlparse(url).hostname or "").lower()
    return any(host == h or host.endswith("." + h) for h in THIRD_PARTY_SKIP_HOSTS)


def fetch_bytes(url: str, max_bytes: int) -> dict[str, Any]:
    if is_legal_url(url):
        return {"url": url, "skipped": "legal_url"}
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept-Encoding": "gzip, deflate",
            "Accept": "text/html,application/xhtml+xml,text/plain,text/markdown,application/javascript,*/*;q=0.8",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SEC) as resp:
            raw = resp.read(max_bytes)
            enc = (resp.headers.get("Content-Encoding") or "").lower()
            if "gzip" in enc:
                raw = gzip.decompress(raw)
            elif "deflate" in enc:
                raw = zlib.decompress(raw)
            return {
                "url": url,
                "final_url": resp.geturl(),
                "status": resp.status,
                "content_type": resp.headers.get("Content-Type", ""),
                "data": raw,
            }
    except urllib.error.HTTPError as exc:
        return {"url": url, "status": exc.code, "error": f"HTTP {exc.code}"}
    except Exception as exc:
        return {"url": url, "status": None, "error": str(exc)}


def safe_filename(url: str, fallback: str) -> str:
    path = urlparse(url).path.strip("/")
    name = path.replace("/", "_") if path else fallback
    name = re.sub(r"[^a-zA-Z0-9._-]+", "_", name)
    return name[:120] or fallback


def extract_plain_text(html_str: str) -> str:
    cleaned = re.sub(r"<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", html_str, flags=re.IGNORECASE | re.DOTALL)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html_lib.unescape(cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def extract_inline_payloads(html_str: str) -> str:
    parts: list[str] = []
    for m in re.finditer(r"<script[^>]*>(.*?)</script>", html_str, flags=re.IGNORECASE | re.DOTALL):
        body = m.group(1).strip()
        if not body:
            continue
        # Decode escaped quotes/newlines from Next.js self.__next_f.push([...])
        if "__next_f" in body or "__NEXT_DATA__" in body or len(body) > 80:
            unescaped = body.replace('\\"', '"').replace("\\n", "\n").replace("\\u0026", "&")
            parts.append(unescaped)
    return "\n".join(parts)


def discover_js_urls(html_str: str, base_url: str) -> list[str]:
    urls: list[str] = []
    seen: set[str] = set()
    patterns = (
        r'<script[^>]+src=["\']([^"\']+)["\']',
        r'<link[^>]+rel=["\']modulepreload["\'][^>]+href=["\']([^"\']+)["\']',
        r'<link[^>]+href=["\']([^"\']+)["\'][^>]+rel=["\']modulepreload["\']',
        r'<link[^>]+as=["\']script["\'][^>]+href=["\']([^"\']+)["\']',
        r'<link[^>]+href=["\']([^"\']+)["\'][^>]+as=["\']script["\']',
    )
    for pat in patterns:
        for m in re.finditer(pat, html_str, flags=re.IGNORECASE):
            full = urljoin(base_url, html_lib.unescape(m.group(1)))
            if full not in seen and not is_legal_url(full) and not is_third_party_tracker(full):
                seen.add(full)
                urls.append(full)
    # Also scan for Next.js / Vite chunk strings inside inline scripts
    for m in re.finditer(r'["\']((?:/_next/static/|/assets/|assets/)[^"\']+\.(?:js|mjs))["\']', html_str):
        full = urljoin(base_url, m.group(1))
        if full not in seen and not is_third_party_tracker(full):
            seen.add(full)
            urls.append(full)
    return urls


def discover_lazy_chunks_from_js(js_text: str, base_url: str) -> list[str]:
    urls: list[str] = []
    seen: set[str] = set()
    for m in re.finditer(r'["\']((?:/?_next/static/chunks/|/?assets/)[^"\'\s]+\.(?:js|mjs))["\']', js_text):
        rel = m.group(1)
        if not rel.startswith("/") and not rel.startswith("http"):
            rel = "/" + rel
        full = urljoin(base_url, rel)
        if full not in seen and not is_third_party_tracker(full):
            seen.add(full)
            urls.append(full)
    return urls


def discover_same_origin_links(html_str: str, base_url: str) -> list[str]:
    base_host = (urlparse(base_url).hostname or "").lower()
    links: list[str] = []
    seen: set[str] = set()
    for m in re.finditer(r'<a[^>]+href=["\']([^"\'#]+)["\']', html_str, flags=re.IGNORECASE):
        full = urljoin(base_url, html_lib.unescape(m.group(1)))
        parsed = urlparse(full)
        if (parsed.hostname or "").lower() != base_host:
            continue
        if is_legal_url(full):
            continue
        if any(ext in parsed.path.lower() for ext in (".png", ".jpg", ".svg", ".css", ".ico", ".pdf")):
            continue
        if full != base_url and full not in seen:
            seen.add(full)
            links.append(full)
    return links[:10]


def scan_text(text: str, source_file: str, extracted: dict[str, list[dict[str, str]]], seen_snips: set[tuple[str, str]]) -> None:
    for cat, pat in PATTERNS.items():
        count = 0
        for m in pat.finditer(text):
            if count >= 60:
                break
            start = max(0, m.start() - 180)
            end = min(len(text), m.end() + 180)
            snippet = re.sub(r"\s+", " ", text[start:end]).strip()
            key = (cat, snippet[:140])
            if key in seen_snips:
                continue
            seen_snips.add(key)
            extracted[cat].append({
                "source_file": source_file,
                "match": m.group(0),
                "snippet": snippet,
            })
            count += 1


def unpack_provider(target: dict[str, Any], out_root: Path) -> dict[str, Any]:
    slug = target["slug"]
    prov_dir = out_root / slug
    docs_dir = prov_dir / "docs"
    bundle_dir = prov_dir / "bundle"
    chunks_dir = bundle_dir / "chunks"
    docs_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)

    docs_saved: list[dict[str, Any]] = []
    for durl in target.get("docs_urls", []):
        res = fetch_bytes(durl, MAX_DOC_BYTES)
        if res.get("status") == 200 and res.get("data"):
            fname = safe_filename(durl, "doc.txt")
            fpath = docs_dir / fname
            fpath.write_bytes(res["data"])
            docs_saved.append({"url": durl, "file": str(fpath), "bytes": len(res["data"])})
        else:
            docs_saved.append({"url": durl, "error": res.get("error", res.get("status", "skipped"))})

    pages_to_fetch = list(target.get("html_pages", []))
    pages_fetched: list[dict[str, Any]] = []
    chunks_downloaded: list[dict[str, Any]] = []
    seen_chunk_urls: set[str] = set()
    extracted: dict[str, list[dict[str, str]]] = {k: [] for k in PATTERNS}
    seen_snips: set[tuple[str, str]] = set()
    plain_excerpts: list[dict[str, str]] = []

    idx = 0
    while idx < len(pages_to_fetch):
        purl = pages_to_fetch[idx]
        idx += 1
        res = fetch_bytes(purl, MAX_DOC_BYTES)
        if res.get("status") != 200 or not res.get("data"):
            pages_fetched.append({"url": purl, "error": res.get("error", res.get("status", "skipped"))})
            continue

        html_text = res["data"].decode("utf-8", errors="replace")
        p_file = bundle_dir / f"page_{idx}.html"
        p_file.write_text(html_text, encoding="utf-8")
        pages_fetched.append({"url": purl, "file": p_file.name, "bytes": len(res["data"])})

        plain = extract_plain_text(html_text)
        plain_excerpts.append({"url": purl, "text": plain[:4000]})
        scan_text(plain, p_file.name + ":plain", extracted, seen_snips)

        inline_payload = extract_inline_payloads(html_text)
        if inline_payload:
            scan_text(inline_payload, p_file.name + ":inline", extracted, seen_snips)

        if target.get("follow_same_origin_links") and idx == 1:
            for extra in discover_same_origin_links(html_text, res.get("final_url", purl)):
                if extra not in pages_to_fetch:
                    pages_to_fetch.append(extra)

        js_urls = discover_js_urls(html_text, res.get("final_url", purl))
        page_chunk_count = 0
        j_idx = 0
        while j_idx < len(js_urls) and page_chunk_count < MAX_CHUNKS_PER_PAGE:
            jurl = js_urls[j_idx]
            j_idx += 1
            if jurl in seen_chunk_urls:
                continue
            seen_chunk_urls.add(jurl)
            cres = fetch_bytes(jurl, MAX_CHUNK_BYTES)
            if cres.get("status") != 200 or not cres.get("data"):
                chunks_downloaded.append({"url": jurl, "error": cres.get("error", cres.get("status"))})
                continue
            page_chunk_count += 1
            cname = safe_filename(jurl, f"chunk_{page_chunk_count}.js")
            cpath = chunks_dir / cname
            cpath.write_bytes(cres["data"])
            chunks_downloaded.append({"url": jurl, "file": cname, "bytes": len(cres["data"])})

            js_str = cres["data"].decode("utf-8", errors="replace")
            scan_text(js_str, f"chunks/{cname}", extracted, seen_snips)

            # Discover lazy chunks referenced inside entry/app chunks
            if page_chunk_count <= 6:
                for lazy in discover_lazy_chunks_from_js(js_str, res.get("final_url", purl)):
                    if lazy not in seen_chunk_urls and lazy not in js_urls:
                        js_urls.append(lazy)

    out_json = {
        "provider": target["provider"],
        "slug": slug,
        "pages_fetched": pages_fetched,
        "docs_saved": docs_saved,
        "chunks_downloaded": chunks_downloaded,
        "match_counts": {k: len(v) for k, v in extracted.items()},
        "extracted_matches": extracted,
        "plain_text_excerpt": plain_excerpts,
    }
    (bundle_dir / "extracted.json").write_text(json.dumps(out_json, indent=2, ensure_ascii=False), encoding="utf-8")
    return {
        "provider": target["provider"],
        "pages": len([p for p in pages_fetched if "bytes" in p]),
        "docs": len([d for d in docs_saved if "bytes" in d]),
        "chunks": len([c for c in chunks_downloaded if "bytes" in c]),
        "matches": out_json["match_counts"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Unpack official web bundles and docs")
    parser.add_argument("--input", required=True, help="Target manifest JSON")
    parser.add_argument("--out-dir", default="providers", help="Output root directory")
    args = parser.parse_args()

    targets = json.loads(Path(args.input).read_text(encoding="utf-8"))
    out_root = Path(args.out_dir)
    summary = [unpack_provider(t, out_root) for t in targets]
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

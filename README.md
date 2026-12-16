# vm-provider-recon (Kreko — 16 Des 2026)

Screening & recon publik provider VM / microVM / cloud sandbox gratis/trial untuk workload compute CPU-only.

## Ringkasan State
- **Registry utama**: [`recon/20261216.jsonl`](recon/20261216.jsonl) — **43 baris valid** (`41 candidate`, `2 blocked`, `0 signup-ok`, `0 exec-ok`, `0 dead`).
- **Catatan handoff**: `old_vm_jsonl_imported: false` — file JSONL dari VM Linux sebelumnya (`20261215.jsonl` 141 baris & `20261216.jsonl` 306 baris) belum tersedia di host Windows ini; dedupe terhadap handoff dijalankan lewat [`recon/handoff-known-providers.json`](recon/handoff-known-providers.json).
- **Spec terukur**: seluruhnya `"belum terukur"` (belum ada akses instance dari Kreko; `signup-ok: 0`, `exec-ok: 0`).

## Peta File untuk Review
- [`STATE.md`](STATE.md) — Ringkasan state terbaru, kandidat terkuat hasil bongkar bundle, konflik terbuka, antrean pengukuran prioritas, dan leads Siklus #2 (`Maritime`, `Boat.dev`).
- [`AGENTS.md`](AGENTS.md) — Batas wajib, kriteria kandidat, rubrik skor deterministik (0–100), dan format laporan.
- [`.agents/rules/recon.md`](.agents/rules/recon.md) & [`.agents/skills/cloud-provider-recon/SKILL.md`](.agents/skills/cloud-provider-recon/SKILL.md) — Rule always-on & prosedur siklus/pack 8-file.
- [`reports/bundle-unpack-20261216.md`](reports/bundle-unpack-20261216.md) — Laporan bongkar JS bundle live & docs `.md` resmi (Zode + 7 kandidat teratas, termasuk koreksi terbuka Siklus #1).
- [`reports/cycle-walkthrough-20261216.md`](reports/cycle-walkthrough-20261216.md) — Walkthrough Siklus #1 (5 lane paralel, cek 10 provider pantauan + ST-Hosting, cek konflik, dan probe teknis publik).
- [`recon/20261216.jsonl`](recon/20261216.jsonl) & [`recon/handoff-known-providers.json`](recon/handoff-known-providers.json) — Registry tervalidasi & seed dedupe handoff.
- `lanes/` — Output mentah per lane (`directories`, `community`, `vps-forums`, `watched-existing`, `conflict-verify`, `cycle2/lane-bundle-unpack-20261216.jsonl`).
- `providers/` — [`probe-20261216.json`](providers/probe-20261216.json), snapshot `/llms.txt` & `.md` resmi, serta `bundle/extracted.json` bukti ekstraksi bundle.
- `scripts/` — Utilitas Python stdlib (`registry_tools.py`, `public_probe.py`, `bundle_unpack.py`, `fetch_extra_docs.py`, `inspect_bundles.py`, `extract_exact_facts.py`, `github_sync.py`).

## Verifikasi Ulang oleh Agent Reviewer
```bash
python3 scripts/registry_tools.py validate --file recon/20261216.jsonl
python3 scripts/registry_tools.py stats --file recon/20261216.jsonl
```

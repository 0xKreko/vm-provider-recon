# vm-provider-recon (Kreko — 16–19 Des 2026)

Screening & recon publik provider VM / microVM / cloud sandbox gratis/trial untuk workload compute CPU-only.

## Ringkasan State (Kumulatif 4 Hari = 304 Baris Valid, 250 Provider Unik)
- **Registry 16 Des**: [`recon/20261216.jsonl`](recon/20261216.jsonl) — **43 baris valid** (`41 candidate`, `2 blocked`, `0 signup-ok`, `0 exec-ok`).
- **Registry 17 Des**: [`recon/20261217.jsonl`](recon/20261217.jsonl) — **114 baris valid** (`102 candidate`, `12 blocked`, `0 signup-ok`, `0 exec-ok`).
- **Registry 18 Des**: [`recon/20261218.jsonl`](recon/20261218.jsonl) — **29 baris valid** (`29 candidate`, `0 blocked`, `0 signup-ok`, `0 exec-ok`).
- **Registry 19 Des (Carbon High Orchestrator + Neon Low Workers)**: [`recon/20261219.jsonl`](recon/20261219.jsonl) — **118 baris valid** (`110 candidate`, `8 blocked`, `0 signup-ok`, `0 exec-ok`; `22` live bundle-verified).
- **Snapshot Dedupe Penuh**: [`recon/all-known-snapshot.json`](recon/all-known-snapshot.json) (`250` provider unik, `246` host) + [`recon/handoff-known-providers.json`](recon/handoff-known-providers.json).
- **Spec terukur**: seluruhnya `"belum terukur"` (belum ada akses instance dari Kreko; `signup-ok: 0`, `exec-ok: 0`).

## Peta File untuk Review
- [`STATE.md`](STATE.md) — State terbaru, top kandidat bundle-verified, koreksi false-positive, deadline giveaway mendesak (`ST-Hosting` 21 Des 18:00 CET), dan antrean pengukuran prioritas.
- [`AGENTS.md`](AGENTS.md), [`.agents/rules/recon.md`](.agents/rules/recon.md), [`.agents/skills/cloud-provider-recon/SKILL.md`](.agents/skills/cloud-provider-recon/SKILL.md) — Aturan, rubrik skor 0–100, dan prosedur siklus/pack 8-file.
- [`reports/mass-recon-20261219.md`](reports/mass-recon-20261219.md) — Laporan mass recon 19 Des (Carbon High orchestrator + Neon Low workers + 22/22 live bundle unpack).
- [`reports/cycle-20261219.md`](reports/cycle-20261219.md), [`reports/cycle-20261218.md`](reports/cycle-20261218.md), [`reports/cycle-20261217.md`](reports/cycle-20261217.md), [`reports/mass-recon-20261217.md`](reports/mass-recon-20261217.md), [`reports/bundle-unpack-20261216.md`](reports/bundle-unpack-20261216.md).
- `recon/` — `20261216.jsonl`..`20261219.jsonl`, `all-known-snapshot.json`, `handoff-known-providers.json`.
- `lanes/` — Output mentah per lane & hasil audit bundle (`20261217`, `20261217_verified`, `20261219`, `20261219_verified`, dll.).
- `providers/` — `probe-20261216.json`, `probe-20261217.json`, `probe-20261219.json`, snapshot `/llms.txt` & `.md` resmi, serta `bundle/extracted.json`.
- `scripts/` — Utilitas Python stdlib (`registry_tools.py`, `public_probe.py`, `bundle_unpack.py`, `github_sync.py`, dll.).

## Verifikasi Ulang oleh Agent Reviewer
```bash
python3 scripts/registry_tools.py validate --file recon/20261219.jsonl
python3 scripts/registry_tools.py stats --file recon/20261219.jsonl
```

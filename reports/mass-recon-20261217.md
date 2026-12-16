# Mass Recon Report — 17 Des 2026 (Swarm 6 Worker)

## 1. Ringkasan Hitungan (`registry_tools.py stats`)
- **Registry hari ini**: [`recon/20261217.jsonl`](../recon/20261217.jsonl) — **57 baris valid** (`43` kandidat baru dari 5 lane swarm + `14` `[material-change]` hasil bongkar bundle live; `12` duplikat lintas lane di-skip, `0` duplikat).
- **Status**: `candidate: 50` | `blocked: 7` | `signup-ok: 0` | `exec-ok: 0` | `dead: 0` (spec terukur: seluruhnya `belum terukur`).
- **Kumulatif 2 hari (`20261216.jsonl` + `20261217.jsonl`)**: `100` baris tervalidasi (`43` + `57`).

## 2. Kandidat Terkuat Hasil Bongkar Bundle (Zero Assumptions)

| Provider | Terpublikasi (vCPU / RAM / Disk) | Limit & Kredit (Terpublikasi + Turunan) | Terukur | Tidak Ditemukan di Bundle/Docs |
| :--- | :--- | :--- | :--- | :--- |
| **E2B** (retry 16 Des ✓) | `8 / 8 GiB / 10 GiB` (default `2 / 0.5 GiB`) | Hobby `$0/mo`, `$100` one-time credit, no card to start, max `1 jam` kontinu, `10` concurrent; `$0.000014/vCPU-s + $0.0000045/GiB-s` (`turunan: $100 / $0.1656/jam = 603.9 jam` @ 2/4; `187.7 jam` @ 8/8) | `belum terukur` | — |
| **Lightning AI Studios** | `null / 16 GB / null` | `1` Studio free `24/7*`, Default (CPU) `16 GB RAM` Free, no credit card, no commitments | `belum terukur` | vCPU & disk cap |
| **Upstash Box** | `2 / 4 GB / 10 GB` | Free `$0`: `10` concurrent boxes, `5 CPU hrs/mo`, auto-pause idle; PAYG Small `$0.10/active CPU-hr` | `belum terukur` | Syarat kartu & KYC |
| **Runloop** (retry 16 Des ✓) | `null / null / 100 GB` | Free Pro Trial, no card, `$50` credit, `100 GB` storage; `$0.108/CPU-hr + $0.0252/GB-hr` (`turunan: $50 / $0.3168/jam = 157.8 jam` @ 2/4) | `belum terukur` | Default preset vCPU/RAM & KYC |
| **CircleCI** | `null / null / null` (docs runner `2–4 / 8–16 / 150 GB`) | Free `$0/mo`, no card, `30,000` credits/mo (`~6,000` min small Docker), `30x` concurrency | `belum terukur` | Default vCPU/RAM/disk di halaman pricing |
| **Superserve** (retry 16 Des ✓) | `4 / 16 GiB / null` | Start free, no card (limited free trial); Dev `$20/mo` includes `$20` usage (`turunan: $20 / $0.1656/jam = 120.8 jam` @ 2/4) | `belum terukur` | Nominal `$` trial credit & disk cap |
| **Deepnote** | `2 / 5 GB / null` | Free forever unlimited `2 vCPU / 5 GB RAM` | `belum terukur` | Disk cap, kartu, KYC |
| **FreeVPS.edu.pl** | `4 / 4 GB / null` | `$0/yr`, no card, KVM root (`4` AMD Ryzen cores, `4 GB` RAM, `4 TB` BW) | `belum terukur` | Disk cap; wajib email `.edu/.ac` (KYC=true) |
| **exe.dev** | `2 / 4 GB / 100 GiB` | `$15/mo`, `7d` trial, persistent KVM Linux VM | `belum terukur` | Card required pada trial |

## 3. Verifikasi Leads 16 Des, Koreksi & Watched Existing
- **Maritime** (`maritime.sh`) & **Boat.dev** (`docs.boat.dev`): keduanya terbongkar — paket mulai `$20/mo` dengan `7d` trial (Boat.dev EU DE/FI/FR; Maritime trial up to `$20`, kartu wajib).
- **Koreksi Zero-Assumption — Saturn Cloud**: halaman `/plans/` live hanya menampilkan reserved GPU endpoints (`$1.10/hr+`) & LLM tokens; klaim free CPU `150h/mo` dari snippet lama `tidak ditemukan di bundle/docs` -> ditandai `blocked`.
- **10 Watched Providers + ST-Hosting**: `0` perubahan material. Giveaway `ST-Hosting` (`2/8/50` Frankfurt) tetap tutup **21 Des 18:00 CET / 22 Des 00:00 WIB**.
- **Probe Teknis Publik**: 17/17 target sukses di [`providers/probe-20261217.json`](../providers/probe-20261217.json).

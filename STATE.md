# STATE.md — VM/Cloud Provider Recon (Kreko)

- **Last Updated**: 2026-12-16 17:27 WIB
- **Workspace**: `c:\Users\jonas\Downloads\KREKO\Mining BNT (LV)\vm-provider-recon`
- **Old VM JSONL Status**: File `~/workspace/vm-providers/recon/20261215.jsonl` (141 baris) & `20261216.jsonl` (306 baris per 15:59 WIB) belum ada di mesin Windows ini (`old_vm_jsonl_imported: false`). Dedupe terhadap handoff dijalankan lewat `recon/handoff-known-providers.json`.
- **Registry Summary (`recon/20261216.jsonl`)**: `scan 43` (36 entri Cycle #1 + 7 `[material-change]` dari bongkar bundle langsung), `candidate 41`, `blocked 2`, `signup-ok 0`, `exec-ok 0`, `dead 0` (spec terukur semua `"belum terukur"`).
- **Bundle-Verified Top Candidates (Zero Assumptions)**:
  - **Zode** (`zode.dev` + `docs.zode.dev/llms-full.txt`): **Koreksi dari snippet lama ($0.0225/hr -> $0.0175/hr)**. Free $10 one-time credit no-card, 2 concurrent sandboxes, `small` (default) `2/4/50 GB` `$0.0175/jam` (`571.4 jam` turunan), `medium` `4/8/50 GB` `$0.035/jam` (`285.7 jam` turunan). Disk gratis 48 jam (termasuk fork), lalu `$0.10/GB-bln` (`$5/bln` untuk 50 GB, running/stopped). Egress `$0`. Region: `eu-central` (Belgium). Saat kredit `$0` tanpa kartu -> `402 credit_exhausted` + auto-hibernate ~15 mnt. KYC: `tidak ditemukan di bundle/docs`.
  - **FOSSVPS** (`fossvps.org`): `2/4/64 GB` KVM Proxmox, no-card/no-KYC, khusus developer FOSS & member aktif LET/LES.
  - **Freestyle** (`freestyle.sh/pricing.md`): **Koreksi** — Persistent VMs **tersedia** di Free ($0, 10 concurrent VMs, 10 saved VMs, 10 snapshots, max `4/8/32 GB`, hard cap `200 vCPU-hr + 400 GiB-RAM-hr + 60,000 GiB-disk-hr + 50 GB transfer/bln`). Kartu opsional ($1 verifikasi auto-refund). Region/KYC: `tidak ditemukan di bundle/docs`.
  - **E2B** (`docs.e2b.dev/billing.md`): Hobby `$0/bln`, `$100` one-time credit, max `8 vCPU / 8 GiB RAM / 25 GiB free disk` (10 GiB default), max `1 jam` kontinu, `10` concurrent.
  - **Superserve** (`docs.superserve.ai/quickstart.md`): Terkonfirmasi `no card required` untuk free trial sandbox pertama; pause checkpoint memory+disk (`$0` compute). Angka `$` kredit & disk cap: `tidak ditemukan di bundle/docs` (`superserve.ai/pricing/` SSL timeout).
  - **Runloop** (`runloop.ai/pricing`): `$50` usage credit `no card`, limit trial: `3` running devboxes / `5` blueprints / `10` snapshots / `100 GB` free storage bln ke-1 (`$0.20/GB-mo`), `$0.108/CPU-hr + $0.0252/GB-hr`. Tabel preset vCPU/RAM: `tidak ditemukan di bundle/docs` (`docs.runloop.ai` SSL timeout).
  - **Blaxel** (`blaxel.ai/pricing` + `docs.blaxel.ai/Security/Quotas.md`): Up to `$200` free credits, `$0.0000115/GB-RAM-sec` active, `$0` standby. Kuota Tier 0 ada di Console (auth-gated, `tidak ditemukan di bundle/docs`).
  - **Fly.io Sprites** (`fly.io/pricing.md` + `sprites.md`): `$1` welcome credit no-card untuk mulai (`$5/bln` + `3` Sprites butuh kartu).
- **Leads Belum Terverifikasi (dari `zode.dev/compare.md`, untuk Cycle #2)**: `Maritime` (`maritime.sh`), `Boat.dev` (`docs.boat.dev`).
- **Watched Existing (10 provider + ST-Hosting)**: 0 perubahan material terverifikasi. ST-Hosting giveaway 2/8/50 tutup 21 Des 18:00 CET / 22 Des 00:00 WIB.
- **Prioritas Pengukuran (Menunggu Kredensial Kreko)**: (1) Ghostdock 2/4/50 -> (2) Prized Micro 2/4/80 -> (3) Dedalus + IDYL -> (4) Civo/DO/Vultr/Replicas/Daytona/DAEX 1 baris gabungan.
- **Jadwal**: Cron lama `vm-provider-recon-hourly` mungkin masih aktif di VM asal; jangan buat `/schedule` duplikat. Mode digest belum dijawab Kreko.

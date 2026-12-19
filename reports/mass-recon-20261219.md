# Mass Recon Report — 19 Des 2026 (Carbon High Orchestrator + Neon Low Workers)

## 1. Arsitektur Swarm & Ringkasan Hitungan (`registry_tools.py stats`)
- **Orchestrator**: `coordinator` + `orchestrator` pada **Gemini Carbon (High)** (filtering Wave 1 -> ekspansi dinamis Wave 2 -> audit 22 live bundle).
- **Workers**: Wave 1 (`scout-sandboxes`, `scout-indie-vps`, `scout-cloud-dev`, `scout-watch`), Wave 2 (`exp-deep-verify`, `exp-ecosystem`, `exp-regional`), dan Phase C (`audit-batch-1`, `audit-batch-2`) pada **Gemini Neon (Low)**.
- **Registry hari ini**: [`recon/20261219.jsonl`](../recon/20261219.jsonl) — **118 baris valid** (`100` provider unik hari ini; `66` dari Wave 1+2 swarm + `22` `[material-change]` hasil bongkar bundle live + `30` dari siklus otomatis pagi; `0` duplikat).
- **Status hari ini**: `candidate: 110` | `blocked: 8` | `signup-ok: 0` | `exec-ok: 0` | `dead: 0` (spec terukur: seluruhnya `belum terukur`).
- **Kumulatif 4 hari (`20261216`..`20261219`)**: **304 baris tervalidasi** (`43 + 114 + 29 + 118`), **250 provider unik / 246 host** di [`recon/all-known-snapshot.json`](../recon/all-known-snapshot.json).

## 2. Kandidat Terkuat Hasil Bongkar Bundle Live (22/22 Unpacked — Zero Assumptions)

| Provider | Terpublikasi (vCPU / RAM / Disk) | Limit & Kredit (Terpublikasi + Turunan) | Terukur | Catatan / Tidak Ditemukan di Bundle |
| :--- | :--- | :--- | :--- | :--- |
| **Pilvio** (`pilvio.com`) | `2 / 4 GB / 50 GB` SSD (custom s.d. `4/8/100`) | `€30` free credit `card_required: false` (Estonia Tallinn/Jõhvi), root SSH + REST API; `€0.0286/jam` @ 2/4/50 (`turunan: €30 / €0.0286/jam = 1049.0 jam`) | `belum terukur` | KYC `tidak ditemukan di bundle/docs` |
| **Vers** (`vers.sh/pricing`) | `32 / 32 GiB / 128 GiB` CloudHV KVM | `$105` free credits (`$5` signup `card_required: false` + `+$100` saat tambah kartu) + `ssh try.vers.sh` tanpa signup; `$0.12/jam` @ 2/4 (`turunan: 41.7 jam` no-card; `875.0 jam` dgn kartu) | `belum terukur` | KYC `tidak ditemukan di bundle/docs` |
| **Briq** (`briq.cloud`) | `2 / 4 GB / 10–20 GB` Firecracker | Hobby `€10` starter credit `card_required: false`, maks `5` concurrent, Medium `2/4` `€0.03/jam` (`turunan: €10 / €0.03/jam = 333.3 jam`), `$0` sleep | `belum terukur` | KYC `tidak ditemukan di bundle/docs` |
| **Leap0** (`leap0.dev`) | `2–8 / 2–8 GB / 10 GiB` Firecracker | Gratis selama public preview, `card_required: false`, checkpoint/restore, SSH/VNC/API/MCP | `belum terukur` | Tanggal akhir preview & KYC `tidak ditemukan` |
| **Isorun** (`isorun.ai`) | `2 / 2 GiB / null` (`4/4` tersedia) | `$50` signup credit `card_required: false`; `2/2` `$0.08/jam` (`turunan: 625.0 jam`), `4/4` `$0.16/jam` (`312.5 jam`), hibernate `$0` | `belum terukur` | `disk_gb` & KYC `tidak ditemukan di bundle/docs` |
| **RuVDS** (`ruvds.com`) | `4 / 8 GB / 90 GB` NVMe KVM | Free test `3 hari` (`72.0 jam`) konfigurasi `<3,000 RUB/bln`, `card_required: false`, `kyc: false` (email + telepon) | `belum terukur` | Beberapa paket Start dasar dikecualikan |
| **PrivateByte** (`privatebyte.com`) | `2 / 4 GB / 50 GB` KVM (`Orbit`) | `/startups` free OSS VPS + `$25` `.edu`/riset + `$100–$500` startup credit; `card_required: false`, `kyc: false` | `belum terukur` | Kredit self-serve instan `$0.50` khusus proxy; VPS perlu aplikasi `/startups` |
| **Depot** (`depot.dev`) | `2 / 4 GB / 25 GB` microVM | `7-day` free trial `card_required: false`, `2,000` sandbox mins (`33.3 jam`), Direct SSH `exec.depot.dev` | `belum terukur` | KYC `tidak ditemukan di bundle/docs` |

## 3. Koreksi Penting dari Bongkar Bundle Live & Pantauan Konflik
- **Smol Machines** -> **`blocked`**: bundle live `/pricing` memastikan **tidak ada kredit gratis tanpa pembayaran** (`$10` sign-up credit baru cair saat pembayaran pertama, `card_required: true`; klaim `$100`/`$5` no-card lama sudah tidak berlaku di situs utama).
- **Zo Computer** -> **`blocked`**: bundle live `/pricing` memastikan Hobby `$0/mo` (`4/16/300 GiB`) memiliki `Included usage credit: None` & `Payment: Card` (`card_required: true`).
- **Krova Cloud** -> **`card_required: true`**: `llms-20261219.md` (update 18 Des 2026) menyatakan *"Add a payment card to activate your account and claim $5 in free credit"* dan membatasi Free cube di `1/2/10` (`714.3 jam`).
- **Styne** -> koreksi klaim direktori `$100` Hobby menjadi Starter `7-day` trial dgn `$5` usage (`312.5 jam` @ 2 vCPU `$0.016/jam`, `card_required: unknown`).
- **IDYL** (watched): dokumen resmi kini memisahkan **24-hour / `$1` no-card Preview** (`20.0 jam` @ Small `2/4/20`, egress allowlist) vs **7-day free trial (`card_required: true`)**; klaim `14d` historis tetap dipertahankan di `notes`.
- **Solari**: resmi `card_required: false` pada Free `$0/mo` (`$3/bln` = `21.7 jam` @ `2/2/20 GB`).
- **VoidRun**: bundle mengonfirmasi `card_required: false` & kredit `INR 4,600` (`$50`, `1258.1 jam` @ 2/4), cap vCPU/RAM/disk `tidak ditemukan di bundle/docs` (`docs.void-run.com` SSL expired).

## 4. Giveaway Aktif & Deadline Mendesak
- **ST-Hosting** (LowEndTalk `2/8/50` NVMe Frankfurt gratis 12 bln, no-card): **TUTUP 21 Des 2026 18:00 CET / 22 Des 00:00 WIB** (< 3 hari lagi; undian 24 Des).
- **Servury** (LowEndTalk `10x` 1 bln `1/2/25` NVMe SEV-SNP Amsterdam, no-card/no-KYC): tutup **30 Des 2026 23:59 UTC (31 Des 06:59 WIB)**.
- **Infrawire** (LowEndTalk `10x` 1 bln `2/4/40` KVM NVMe): tutup **31 Des 2026**.
- **T Cloud Public / Open Telekom Cloud** (`€250` voucher `2/4` OpenStack = `1890.3 jam`): klaim voucher s.d. **31 Des 2026**.

## 5. Bukti Teknis Publik
- 22/22 hasil probe HTTP TTFB, DNS, TLS, RDAP, `/openapi.json`, dan snapshot `/llms.txt` tersimpan di [`providers/probe-20261219.json`](../providers/probe-20261219.json).

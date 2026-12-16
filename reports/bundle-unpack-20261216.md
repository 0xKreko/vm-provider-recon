# Bundle & Official Docs Unpack — 16 Des 2026

Seluruh angka di bawah diambil langsung dari HTML/JS bundle live dan file `.md` / `llms-full.txt` resmi yang diunduh oleh [`scripts/bundle_unpack.py`](../scripts/bundle_unpack.py) dan [`scripts/fetch_extra_docs.py`](../scripts/fetch_extra_docs.py). Yang tidak ada di bundle/docs ditulis `tidak ditemukan di bundle/docs`.

## 1. Zode (`zode.dev`, `console.zode.dev`, `docs.zode.dev`)
- **Sumber terbongkar**:
  - `https://zode.dev/` (`page_1.html`, `170,187` bytes + 12 Next.js chunks)
  - `https://console.zode.dev/` (`page_2.html`, `1,114` bytes + `assets_index-BQC4Kh9-.js` `1,801,386` bytes + `assets_Terminal-CXwjFnZ-.js` `341,910` bytes)
  - `https://docs.zode.dev/pricing` (`176,006` bytes) & `/concepts/sandboxes` (`210,038` bytes)
  - [`providers/zode/docs/llms-full.txt`](../providers/zode/docs/llms-full.txt) (`390,131` bytes), [`providers/zode/docs/compare.md`](../providers/zode/docs/compare.md) (`6,332` bytes), [`providers/zode/docs/agents.md`](../providers/zode/docs/agents.md) (`3,996` bytes)
- **Koreksi dari Siklus #1**:
  - Siklus #1 salah mencatat `$0.0225/jam` (`444.4 jam`), `disk_gb: null`, `region: unknown` dari snippet lama.
  - **Fakta bundle/docs resmi**:
    - Harga compute: **`$0.00875 / vCPU-jam`** (billed per second; setiap vCPU termasuk 2 GB RAM):
      - `small` (default): **2 vCPU / 4 GB RAM / 50 GB disk — `$0.0175/jam`** (turunan: `$10 / $0.0175/jam = 571.4 jam`)
      - `medium` (alias lama `default`): **4 vCPU / 8 GB RAM / 50 GB disk — `$0.035/jam`** (turunan: `$10 / $0.035/jam = 285.7 jam`)
      - `large`: **8 vCPU / 16 GB RAM / 110 GB disk — `$0.070/jam`**
      - `xlarge`: **16 vCPU / 32 GB RAM / 250 GB disk — `$0.140/jam`**
    - **Storage**: Gratis **48 jam pertama** (termasuk fork), lalu **`$0.10 / GB-bulan`** (prorated per detik, baik `running` maupun `stopped`; `$5.00/bln` untuk 50 GB).
    - **Egress**: **`$0`** (no egress charge).
    - **Free Plan**: **`$10` kredit one-time, tanpa kartu**, **2 sandbox concurrent** (Pro `$20/bln` = 15 concurrent; Team `$100/bln` = 50 concurrent).
    - **Kredit habis tanpa kartu**: `POST` create/fork/start gagal `402 credit_exhausted`, dan sandbox yang sedang `running` di-`stop` (hibernate, tidak dihapus) dalam ~15 menit.
    - **Region**: **`eu-central`** (Google Cloud `europe-west1`, Belgia); US East coming soon.
    - **Auth & API**: `zode login` device flow (konfirmasi di `console.zode.dev`, kode berlaku 15 menit) atau `ZODE_TOKEN` di `https://api.zode.dev` (`POST /v1/sandboxes/{id}/exec` batas 55 detik; `wss://api.zode.dev/v1/sandboxes/{id}/attach` untuk shell/command panjang; MCP 15 tools).
    - **KYC**: `tidak ditemukan di bundle/docs`.

## 2. Koreksi & Verifikasi 7 Kandidat Teratas Lainnya

| Provider | Koreksi Siklus #1 -> Fakta Bundle/Docs | Tidak Ditemukan di Bundle/Docs | Sumber |
| :--- | :--- | :--- | :--- |
| **Freestyle** | Siklus #1 sebut "ephemeral on Free". Docs resmi: **Persistent VMs = ✓ di Free** (`10` concurrent, `10` saved VMs, `10` snapshots, max `4/8/32 GB`; hard cap `200 vCPU-hr + 400 GiB-RAM-hr + 60,000 GiB-disk-hr + 50 GB transfer/bln`). Kartu opsional (`$1` verifikasi auto-refund). | Region, KYC, syarat wajib/tidaknya kartu saat signup | [`pricing.md`](../providers/freestyle/docs/pricing.md) |
| **Superserve** | Siklus #1 `card_required: unknown`. Docs resmi: **"Start free, no card required. A new account gets a limited free trial for its first sandbox."** Pause checkpoint full memory+disk (`$0` compute). | Nilai `$` trial credit & cap disk (`superserve.ai/pricing/` SSL timeout) | [`quickstart.md`](../providers/superserve/docs/quickstart.md) |
| **Runloop** | Bundle `runloop.ai/pricing` konfirmasi: **No Credit Card Required**, **`$50` Usage Credit**, limit trial **`3` Running Devboxes / `5` blueprints / `10` snapshots / `3` objects**, **`100 GB` Free Storage bln ke-1** (`$0.20/GB-mo`), `$0.108/CPU-hr + $0.0252/GB-hr`. | Tabel preset vCPU/RAM & KYC (`docs.runloop.ai` SSL timeout) | [`extracted.json`](../providers/runloop/bundle/extracted.json) |
| **E2B** | `docs.e2b.dev/billing.md` konfirmasi: Hobby `$0/mo`, **`$100` one-time credits**, max **`8 vCPU / 8 GiB RAM / 25 GiB free disk`** (`10 GiB` default), max **`1 jam` continuous runtime**, **`10` concurrent**, `1/sec` create. | Rate `$/sec` spesifik & aturan verifikasi kartu `$5` (`e2b.dev/pricing` SSL timeout) | [`billing.md`](../providers/e2b/docs/billing.md) |
| **Blaxel** | `blaxel.ai/pricing` + `Quotas.md`: PAYG `$0 + usage`, up to **`$200` free credits**, `$0.0000115/GB-RAM-sec` active, `$0` standby (~25ms resume), `$0.20/GB-mo` snapshot. Promo credit tidak naikkan quota tier; Tier 0 butuh payment method + top-up untuk naik Tier 1. | Angka kuota Tier 0 & wajib/tidaknya kartu Tier 0 (ada di Console auth-gated) | [`quotas.md`](../providers/blaxel/docs/quotas.md) |
| **Fly.io Sprites** | `fly.io/pricing.md` + `sprites.md`: **`$1` welcome credit no-card** untuk mulai; Free plan `$5/mo` + `3` Machines & `3` Sprites **butuh kartu**; `$0.0385/CPU-hr` + `$0.021875/GB-hr` RAM + `$0.50/GB-mo` hot / `$0.02/GB-mo` cold. | Cap RAM maksimal per Sprite | [`pricing.md`](../providers/fly-io-sprites/docs/pricing.md) |
| **FOSSVPS** | `fossvps.org` konfirmasi: **2 vCPU / 4 GiB RAM / 64 GiB HDD**, Dual stack NAT + IPv6, Proxmox KVM; khusus developer FOSS & member aktif LET/LES. | — | [`extracted.json`](../providers/fossvps/bundle/extracted.json) |

## 3. Leads Baru dari `zode.dev/compare.md` (Belum Diverifikasi, Untuk Siklus Berikutnya)
- `Maritime` (`https://maritime.sh`) & `Boat.dev` (`https://docs.boat.dev`).

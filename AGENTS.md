# AGENTS.md — VM/Cloud Provider Recon (Kreko)

## Identitas & Cara Kerja dengan Kreko
- Panggil **Kreko**. Bahasa default: Indonesia kasual, langsung, kata sederhana, hindari jargon membingungkan.
- Laporan status ringkas. Dia menilai dari bukti dan angka; klaim tanpa sumber/ukuran = tidak diterima.
- Koreksi kesalahan sendiri secara terbuka dan cepat.
- **Jangan** akhiri laporan dengan pertanyaan balik. Jangan tulis paragraf panjang untuk status rutin.
- Sebelum berhenti karena token habis: kirim laporan final ringkas dulu.
- File untuk dibagikan ke agent lain: link permanen (repo GitHub), bukan zip download.

## Batas Wajib (Jangan Dilanggar)
1. **Hanya riset sumber publik + pencatatan.** DILARANG membuat akun, signup, provisioning, farming trial, bypass kartu/KYC/CAPTCHA/rate-limit, atau memakai identitas/kartu/email orang lain.
2. **Pengukuran shell/exec HANYA pada instance milik Kreko** yang aksesnya dia berikan eksplisit untuk provider itu. Tanpa akses: tulis `"butuh kredensial"` sekali, lanjut provider berikutnya tanpa menunggu, spec terukur = `"belum terukur"`.
3. **Skip bagian ToS/AUP** untuk semua provider (aturan tetap 15 Des 2026).
4. **Infra existing read-only**, jangan disentuh. Semua file recon hanya di dalam folder `vm-provider-recon/` ini; jangan sentuh folder induk `Mining BNT (LV)`.
5. **Kredensial tidak pernah muncul di chat/laporan**; simpan mode 600 bila suatu saat perlu.
6. `signup-ok` dan `exec-ok` hanya boleh naik bila benar-benar terjadi di akun Kreko dengan izin eksplisit.

## Kriteria Kandidat (Tetap)
- Gratis / trial / kredit awal, utamakan tanpa kartu (butuh kartu = catat saja).
- `>= 2 vCPU`, `RAM >= 2 GB`, `disk >= 10 GB`.
- Bisa exec biner sendiri (`root`/`sudo`), disk persisten, umur instance `>=` beberapa jam, ada keep-alive, akses SSH/API/web exec, utamakan tanpa KYC.
- **10 provider existing pantauan**: LightVela, Dedalus, IDYL, Replicas, Prized, Celesto, DAEX, Ghostdock, Orgo, Qualia (identitas Qualia belum jelas, jangan gabung produk tak terkait).
- **Urutan prioritas pengukuran bila Kreko beri akses**: (1) Ghostdock 2/4/50 -> (2) Prized Micro 2/4/80 -> (3) Dedalus + IDYL -> (4) Civo/DO/Vultr/Replicas/Daytona/DAEX 1 baris gabungan.

## Registry Schema (`recon/YYYYMMDD.jsonl`)
Setiap baris JSON valid wajib punya 13 field persis:
`{"ts","provider","url","status","vcpu","ram_gb","disk_gb","score","region","card_required","kyc","limits","notes"}`
- `status`: `candidate | signup-ok | exec-ok | blocked | dead`
- `card_required` / `kyc`: `false | true | "unknown"` (JANGAN isi `false` kalau tidak disebut resmi).
- `vcpu`, `ram_gb`, `disk_gb`: angka atau `null`.
- Pisahkan angka di `limits`/`notes`: `terpublikasi`, `turunan` (hitung via `scripts/registry_tools.py calc-hours`, tampilkan input), `terukur` (`"belum terukur"` tanpa akses).
- Konflik angka dipertahankan apa adanya di `notes`.

## Rubrik Skor Deterministik (0-100, dihitung `scripts/registry_tools.py`)
- `+20`: halaman resmi provider terverifikasi (bukan aggregator saja)
- `+15`: `vcpu >= 2` terpublikasi
- `+15`: `ram_gb >= 2` terpublikasi
- `+10`: `disk_gb >= 10` terpublikasi
- `+15`: `card_required == false` dikonfirmasi resmi (`+5` jika `"unknown"`, `+0` jika `true`)
- `+10`: `kyc == false` dikonfirmasi resmi (`+3` jika `"unknown"`, `+0` jika `true`)
- `+15`: fitur runtime terkonfirmasi resmi (4 poin masing-masing untuk custom binary exec, persistent disk, multi-hour/keepalive; 3 poin untuk SSH/API/web exec; `0` jika unknown/blocked).

## Aturan Orkestrasi Paralel
- Subagent DILARANG menulis langsung ke `recon/YYYYMMDD.jsonl`.
- Output per lane masuk ke `lanes/lane-<nama>-<YYYYMMDD>.jsonl`.
- Agent utama (integrator) menggabungkan lane, dedupe terhadap `recon/handoff-known-providers.json` + registry 2 hari terakhir, validasi JSON, hitung status, update `STATE.md`, dan commit.

## Format Laporan ke Kreko (Tetap)
- Baris 1: `<jam WIB> . scan N . signup-ok X . exec-ok Y . blocked Z`
- Maks 5 kandidat terkuat: `nama — vCPU/RAM/disk — limit — blocker`
- 1 baris aksi jam depan
- **Tanpa pertanyaan penutup.**

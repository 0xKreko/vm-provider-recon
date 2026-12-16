# Recon Cycle #1 Walkthrough (16 Des 2026)

> File JSONL dari VM lama (`~/workspace/vm-providers/recon/20261215.jsonl` 141 baris & `20261216.jsonl` 306 baris) belum tersedia di mesin Windows ini (`old_vm_jsonl_imported: false`). Dedupe terhadap handoff dijalankan lewat [`recon/handoff-known-providers.json`](../recon/handoff-known-providers.json), dan seluruh temuan baru + update konflik siklus ini tercatat di [`recon/20261216.jsonl`](../recon/20261216.jsonl).

## 1. Ringkasan Hitungan (`registry_tools.py stats`)
- **Siklus #1 awal**: `36` baris (`27` kandidat baru dari Lane A/B/C + `9` `[conflict-check]` dari Lane E; `7` duplikat antar-lane di-skip)
- **Setelah bongkar bundle (`lanes/cycle2/lane-bundle-unpack-20261216.jsonl`)**: `43` baris total (`41 candidate`, `2 blocked`, `0 signup-ok`, `0 exec-ok`, `0 dead`)
- **Validasi JSONL**: `OK` (0 error skema, 0 duplikat non-update)

## 2. Watched Existing (10 Provider) & Giveaway Deadline
- **10 provider pantauan** (`LightVela`, `Dedalus`, `IDYL`, `Replicas`, `Prized`, `Celesto`, `DAEX`, `Ghostdock`, `Orgo`, `Qualia`): **0 perubahan material terverifikasi**.
- **Qualia**: teridentifikasi sebagai **Qualia by Quadrillion Labs** (`quadrillion.ai`, platform riset AI yang memakai Sailboxes microVM di balik layar, bukan VM umum); tidak digabung dengan `quali.com` atau `qualia.com`.
- **ST-Hosting**: giveaway `2/8/50` gratis 12 bln Frankfurt tetap tutup **21 Des 18:00 CET (22 Des 00:00 WIB)**.

## 3. Verifikasi Konflik Terbuka & Shortlist Pending
- **IDYL**: `idyl.sh` kini menampilkan **14 hari** trial no-card (maks 100 jam di Small); klaim 7 hari lama tetap dipertahankan di `notes`.
- **Ghostdock**: Free €0 no-card; docs Team ada di `docs.ghostdock.ai` tapi spesifikasi per-VM Team belum dipublikasikan.
- **Modal**: Starter `$30/bln` wajib kartu di `modal.com/pricing`; `$1` no-card belum terverifikasi resmi (keduanya dipertahankan).
- **Server Basket**: `7 hari` (Cloud VPS) vs `30 hari` (Managed Bare Metal/Dedicated) — keduanya valid sesuai tier.
- **ByteAsk**: `$5/bln` (`byteask.ai`) vs `$50` (Product Hunt); khusus sandbox agent C/C++ (status `blocked` untuk VM umum).
- **AlaVPS**: halaman resmi tidak punya docs trial/kartu terindeks; konflik belum terselesaikan.
- **Shortlist pending Kreko**: `Vertex Nodes` (2/4/50 no-card, terverifikasi resmi), `HopX` (`$200` kredit no-card, terverifikasi resmi), `Cathedral` (`cathedral.computer` ada, namun angka `$20`/50 GB masih dari listing ekosistem).

## 4. Probe Teknis Publik (`public_probe.py`) & Browser Subagent
- **Browser Subagent**: mengunjungi `https://zode.dev` (terverifikasi `BROWSER_HOST_FACTS`), namun terblokir kendala persepsi/screenshot di environment (`latest_screenshot: none`) sehingga tidak ada screenshot yang disematkan.
- **Probe Teknis Publik** ([`providers/probe-20261216.json`](../providers/probe-20261216.json)):

| Provider | HTTP | TTFB (ms) | `/llms.txt` | `/openapi.json` | TLS Issuer | RDAP Registered |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Zode | 200 | 310.9 | 200 (saved) | 404 | Google Trust Services | 2025-10-18 |
| Runloop | 200 | 177.5 | 200 (saved) | 404 | Let's Encrypt | unknown (timeout) |
| E2B | 200 | 465.9 | 200 (saved) | 200 | Let's Encrypt | 2023-04-03 |
| Blaxel | 200 | 181.5 | 200 (saved) | 404 | Google Trust Services | 2025-02-17 |
| Superserve | 200 | 815.0 | 200 (saved) | 404 | Let's Encrypt | 2026-01-22 |
| FOSSVPS | 200 | 958.2 | 404 | 404 | Let's Encrypt | 2025-07-23 |
| Fly.io Sprites | 200 | 473.8 | 200 (saved) | 200 | Let's Encrypt | unknown (HTTP 404) |
| Freestyle | 200 | 182.5 | 200 (saved) | 200 | Google Trust Services | unknown (HTTP 404) |

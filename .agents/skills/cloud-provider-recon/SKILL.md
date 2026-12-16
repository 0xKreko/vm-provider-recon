---
name: cloud-provider-recon
description: >-
  Run a Kreko VM/cloud provider recon cycle (parallel lanes, read-only browser verification,
  public technical probing, JSONL dedupe/validation, STATE.md update, and concise reporting)
  or execute an 8-file deep-dive setup pack when Kreko requests it.
---

# Cloud Provider Recon Skill

## A. Siklus Recon Rutin (Target >= 15 kandidat baru / perubahan material)

1. **Baca State Awal**:
   - Baca `STATE.md`, `recon/handoff-known-providers.json`, dan `recon/YYYYMMDD.jsonl` (jika sudah ada).
   - Pastikan tidak mengulang provider di `handoff-known-providers.json` kecuali ada `[material-change]` atau `[conflict-check]`.

2. **5 Lane Paralel (`research` subagent, output terpisah)**:
   - Lane A (`directories`): `free-for.dev`, `awesome-*`, GitHub topics (`microvm`, `firecracker`, `cloud-sandbox`, `free-vps`, `developer-vm`).
   - Lane B (`community`): Reddit (`r/selfhosted`, `r/VPS`, `r/webhosting`, `r/homelab`), HN `Show HN`, Product Hunt.
   - Lane C (`vps-forums`): LowEndTalk, LowEndBox, indie/regional KVM trial, giveaway/deadline aktif.
   - Lane D (`watched-existing`): Cek perubahan kuota/harga 10 provider pantauan (`LightVela, Dedalus, IDYL, Replicas, Prized, Celesto, DAEX, Ghostdock, Orgo, Qualia`) + cek deadline `ST-Hosting`.
   - Lane E (`conflict-verify`): Cek halaman resmi untuk konflik terbuka (`IDYL`, `Ghostdock`, `Modal`, `Server Basket`, `ByteAsk`, `AlaVPS`) dan shortlist (`Vertex Nodes`, `Cathedral`, `HopX`).
   - Simpan hasil tiap lane ke `lanes/lane-<nama>-<YYYYMMDD>.jsonl`.

3. **Verifikasi Browser Read-Only (`/browser`, `Model: "flash"`)**:
   - Buka halaman pricing/free-tier/docs kandidat terkuat yang JS-heavy atau butuh bukti visual.
   - DILARANG isi form, login, klik klaim trial, atau bypass CAPTCHA.
   - Screenshot angka/limit sebagai bukti artifact dan cek `BROWSER_HOST_FACTS`.

4. **Probe Teknis Publik (`scripts/public_probe.py`)**:
   - Jalankan untuk shortlist kandidat baru: HTTP status + TTFB, `/.well-known/`, `/openapi.json`, `/llms.txt` (simpan snapshot ke `providers/<slug>/llms-YYYYMMDD.md`), `/sitemap.xml`, DNS A/AAAA, TLS issuer, RDAP domain age.

5. **Integrasi, Validasi, Hitung Turunan, Commit**:
   - Hitung turunan jam kredit dengan `python scripts/registry_tools.py calc-hours --credit X --rate Y`.
   - Jalankan `python scripts/registry_tools.py integrate ...`, `validate ...`, `stats ...`.
   - Update `STATE.md` dan `git commit` di dalam `vm-provider-recon/`.

6. **Artifact & Laporan**:
   - Tulis artifact task list & walkthrough singkat dengan screenshot terverifikasi.
   - Kirim laporan ringkas ke Kreko sesuai format di `AGENTS.md`, **tanpa pertanyaan penutup**.

---

## B. Deep-Dive Pack 8 File (Hanya jika Kreko minta `"dalemin X kyk sebelumnya"`)

Buat plan singkat dulu, lalu susun 8 file di `providers/<slug>/` **tanpa bagian ToS/AUP**:
1. `README.md` — Ringkasan spec terpublikasi, status akses, arsitektur singkat.
2. `api-spec.md` — Endpoint resmi + URL docs, atau hasil uji endpoint publik (status code + kutipan). Jika tidak ada, tulis `"tidak ditemukan"`.
3. `client.py` — Python stdlib client dengan subcommand `smoke` (uji non-destruktif / butuh kredensial eksplisit).
4. `keepalive.md` — Mekanisme sleep/idle/resume resmi atau `"tidak ditemukan"`.
5. `quota.md` — Limit kredit, jam awake, CPU/RAM/disk, rate, dan hitungan turunan.
6. `network.md` — Egress/ingress, public IP, port, DNS/TLS/TTFB probe.
7. `pitfalls.md` — Konflik angka, blocker kartu/KYC, batasan runtime yang terpublikasi.
8. `checklist.md` — Langkah verifikasi saat Kreko memberi akses instance.

Push ke repo GitHub publik `<provider>-setup-pack`, verifikasi raw URL bisa dibuka tanpa login, lalu kirim link repo + raw URL ke Kreko.

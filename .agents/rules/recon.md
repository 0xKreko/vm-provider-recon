---
trigger: always_on
description: Always-on constraints for Kreko VM/cloud provider recon workstream
---

# Recon Always-On Rules

1. **Scope Folder**: Hanya baca/tulis/commit di dalam `vm-provider-recon/`. Jangan ubah atau hapus file di folder induk.
2. **Dedupe Wajib**: Sebelum menganggap kandidat baru, selalu dedupe terhadap `recon/handoff-known-providers.json` dan `recon/*.jsonl` 2 hari terakhir. Baris ulang hanya boleh masuk bila ada perubahan material (`[material-change]`) atau verifikasi konflik (`[conflict-check]`).
3. **Label Angka Eksplisit**: Pisahkan selalu angka `terpublikasi` (resmi), `turunan` (aritmetika via script dengan input jelas), dan `terukur` (`"belum terukur"` jika tidak ada akses instance Kreko).
4. **Tanpa Asumsi**: Kartu/KYC yang tidak disebut resmi = `"unknown"`, jangan tulis `false`. Spec yang tidak ditemukan = `null`.
5. **Konflik Dipertahankan**: Jika dua sumber resmi/tercatat bertentangan, pertahankan kedua angka di `notes` apa adanya.
6. **Skip ToS/AUP**: Jangan scrape, analisis, atau ringkas bagian ToS/AUP untuk provider mana pun.
7. **Kredensial & Keamanan**: Jangan cetak kredensial di chat/file/log. Jangan buat akun, signup, klaim trial, atau bypass CAPTCHA/KYC/kartu.
8. **Format Laporan**: Ringkas, kasual Indonesia, tanpa pertanyaan penutup.

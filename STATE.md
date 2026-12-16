# STATE.md — VM/Cloud Provider Recon (Kreko)

- **Last Updated**: 2026-12-16 17:00 WIB
- **Workspace**: `c:\Users\jonas\Downloads\KREKO\Mining BNT (LV)\vm-provider-recon`
- **Old VM JSONL Status**: File `~/workspace/vm-providers/recon/20261215.jsonl` (141 baris) & `20261216.jsonl` (306 baris per 15:59 WIB) belum ada di mesin Windows ini (`old_vm_jsonl_imported: false`). Dedupe terhadap handoff dijalankan lewat `recon/handoff-known-providers.json`.
- **Execution Counts**: `signup-ok: 0`, `exec-ok: 0` (belum ada akses instance dari Kreko).
- **Shortlist Coba-Dulu (Pending Kreko)**:
  - Vertex Nodes: 2/4/50 free no-card
  - Cathedral: 2/4/50 ($20 kredit, ~2.000 jam turunan)
  - HopX: 2/4/10 ($200 kredit, ~1.200 jam turunan)
  - ST-Hosting: giveaway 2/8/50 gratis 12 bln, entry tutup 21 Des 18:00 CET (22 Des 00:00 WIB)
- **Prioritas Pengukuran (Menunggu Kredensial Kreko)**:
  1. Ghostdock 2/4/50 (`belum terukur`)
  2. Prized Micro 2/4/80 (`belum terukur`)
  3. Dedalus + IDYL (`belum terukur`)
  4. Civo/DO/Vultr/Replicas/Daytona/DAEX (1 baris status gabungan)
- **Konflik Terbuka**: IDYL (7 vs 14 hari), Ghostdock (Team homepage vs docs), Modal ($30 vs $1 no-card), Server Basket (7 vs 30 hari), ByteAsk ($5 vs $50), AlaVPS (klaim kartu bertentangan).
- **Jadwal**: Cron lama `vm-provider-recon-hourly` mungkin masih aktif di VM asal; jangan buat `/schedule` duplikat sebelum Kreko konfirmasi. Mode digest belum dijawab Kreko.

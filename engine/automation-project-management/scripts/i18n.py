"""Indonesian labels for report tables and status values. Text written by users is never translated."""

HEADS = {"Field": "Bidang", "Value": "Nilai", "Measure": "Ukuran", "Metric": "Metrik", "Kind": "Jenis", "Phase": "Fase",
         "Budget": "Anggaran", "Actual cost": "Biaya aktual", "Cost category": "Kategori biaya", "Milestone": "Tonggak",
         "Baseline": "Baseline", "Forecast / actual": "Prakiraan / aktual", "Slip (wd)": "Mundur (hari kerja)",
         "Activity": "Aktivitas", "Baseline finish": "Selesai baseline", "Forecast": "Prakiraan", "Float": "Float",
         "Start": "Mulai", "Finish": "Selesai", "Days": "Hari", "Risk": "Risiko", "Score": "Skor", "Rating": "Peringkat",
         "Owner": "Penanggung jawab", "Mitigation": "Mitigasi", "Status": "Status", "Issue": "Masalah",
         "Severity": "Keparahan", "Due": "Tenggat", "Plan": "Rencana", "Dependency": "Ketergantungan", "Type": "Tipe",
         "Required": "Dibutuhkan", "Impact": "Dampak", "Resource": "Sumber daya", "Role": "Peran",
         "Capacity %": "Kapasitas %", "Avg use %": "Rata-rata pakai %", "Peak %": "Puncak %", "Planned h": "Jam rencana",
         "Actual h": "Jam aktual", "Flags": "Tanda", "Deliverable": "Hasil", "Progress %": "Kemajuan %",
         "Acceptance criteria": "Kriteria penerimaan", "Criterion": "Kriteria",
         "Pass / Fail / Not tested": "Lulus / Gagal / Belum diuji", "Description": "Uraian", "Requestor": "Pemohon",
         "Schedule": "Jadwal", "Approved by": "Disetujui oleh", "Name": "Nama", "Interest": "Kepentingan",
         "Audience": "Audiens", "Purpose": "Tujuan", "Channel": "Saluran", "Frequency": "Frekuensi",
         "Escalation": "Eskalasi", "Check": "Pemeriksaan", "Result": "Hasil uji", "Sign-off": "Pengesahan",
         "Vendor": "Vendor", "Contract": "Kontrak", "Area": "Area", "What happened": "Kejadian",
         "Recommendation": "Rekomendasi", "Recorded by": "Dicatat oleh", "Accountable": "Akuntabel"}

# Applied only to the label column of Field / Measure tables.
LABELS = {"Project": "Proyek", "Reporting date": "Tanggal laporan", "Data as of": "Data per tanggal",
          "Project version": "Versi proyek", "Title": "Judul", "Project ID": "ID proyek", "Sponsor": "Sponsor",
          "Project manager": "Manajer proyek", "Methodology": "Metodologi", "Start / end": "Mulai / selesai",
          "Schedule variance (SV)": "Varians jadwal (SV)", "Cost variance (CV)": "Varians biaya (CV)",
          "Baseline": "Baseline"}

# Fixed status words produced by the scripts.
VALUES = {"Achieved": "Tercapai", "Delayed": "Terlambat", "Not yet due": "Belum jatuh tempo", "Critical": "Kritis",
          "High": "Tinggi", "Medium": "Sedang", "Low": "Rendah", "Open": "Terbuka", "None recorded.": "Belum ada catatan.",
          "TO BE CONFIRMED": "PERLU DIKONFIRMASI", "not available": "tidak tersedia", "NO OWNER": "TANPA PENANGGUNG JAWAB",
          "none": "belum ada", "no status date recorded": "belum ada tanggal status"}

COLUMNS_WITH_STATUS = ("Status", "Rating", "Severity")


def table(block):
    if not isinstance(block, dict):
        return VALUES.get(block, block) if isinstance(block, str) else block
    head = block["head"]
    rows = []
    for r in block["rows"]:
        row = [VALUES.get(v, v) if head[i] in COLUMNS_WITH_STATUS or v in ("not available", "TO BE CONFIRMED", "NO OWNER", "none", "no status date recorded") else v
               for i, v in enumerate(r)]
        if head[0] in ("Field", "Measure"):
            row[0] = LABELS.get(row[0], row[0])
        rows.append(row)
    return {"head": [HEADS.get(h, h) for h in head], "rows": rows}


# Wording of the automation run. English comes from the code that raises each fact.
RUN = {
    "en": {"title": "Automation summary", "blocked": "Automation blocked", "fix": "Fix these input errors, then run again.",
           "line": "Status date {}. Forecast finish {}. SPI {}, CPI {}.", "not set": "not set",
           "changes": "Changes since the last run", "actions": "Actions", "none": "None.", "skipped": "Skipped outputs",
           "for": "actions for", "draft": "Draft, not sent. Status date {}.", "due": "due", "kpis": "KPIs",
           "first": "First automation run: nothing to compare with.", "same": "No change since the last run.",
           "New": "New", "Cleared": "Cleared", "planned": "{}: planned start {}.", "na": "not available",
           "Forecast finish": "Forecast finish", "Health": "Health"},
    "id": {"title": "Ringkasan otomatisasi", "blocked": "Otomatisasi terhenti", "fix": "Perbaiki kesalahan data ini, lalu jalankan lagi.",
           "line": "Tanggal status {}. Prakiraan selesai {}. SPI {}, CPI {}.", "not set": "belum diisi",
           "changes": "Perubahan sejak run terakhir", "actions": "Tindakan", "none": "Tidak ada.", "skipped": "Output yang dilewati",
           "for": "tindakan untuk", "draft": "Draf, belum dikirim. Tanggal status {}.", "due": "tenggat", "kpis": "KPI",
           "first": "Run otomatis pertama: belum ada pembanding.", "same": "Tidak ada perubahan sejak run terakhir.",
           "New": "Baru", "Cleared": "Selesai", "planned": "{}: rencana mulai {}.", "na": "tidak tersedia",
           "Forecast finish": "Prakiraan selesai", "Health": "Kondisi"},
}

KINDS = {"Milestone at risk": "Tonggak berisiko", "Task likely to be delayed": "Pekerjaan berpotensi terlambat",
         "Blocked task": "Pekerjaan terhambat", "Vendor delivery risk": "Risiko pengiriman vendor",
         "Budget overrun risk": "Risiko anggaran terlampaui", "Data gap": "Data kurang",
         "Resource bottleneck": "Sumber daya kelebihan beban", "Confirm start": "Konfirmasi mulai",
         "Starts soon": "Segera mulai", "Overdue issue": "Masalah lewat tenggat", "Overdue action": "Tindakan lewat tenggat",
         "Dependency due": "Ketergantungan jatuh tempo", "Decision needed": "Perlu keputusan"}

WARNINGS = {
    "Milestone at risk": "{name} diperkirakan mundur {slip} hari kerja dari baseline. Tinjau pendahulunya dan sepakati pemulihan.",
    "Task likely to be delayed": "{name} tertinggal {gap} poin dari rencana. Konfirmasi sisa durasi; tambah sumber daya atau ubah urutan.",
    "Blocked task": "{name} terhambat. Tetapkan penanggung jawab dan tanggal penyelesaian hambatan.",
    "Vendor delivery risk": "{name}: {thing} terlambat atau diperkirakan terlambat. Minta tanggal pemulihan dan cek SLA kontrak.",
    "Budget overrun risk": "Efisiensi biaya di bawah rencana. Tinjau selisih biaya terbesar dan posisi kontingensi.",
    "Resource bottleneck": "{name} kelebihan beban. Ratakan pekerjaan atau tambah kapasitas.",
    "Data gap": "Kinerja biaya belum dinilai. Lengkapi datanya.",
}

# Validator codes that become actions; the validator's own message follows as the detail.
GAPS = {"missing-owner": "Ada pekerjaan tanpa penanggung jawab", "missing-risk-owner": "Ada risiko tanpa pemilik",
        "missing-actual": "Ada realisasi yang belum dicatat", "missing-actual-cost": "Biaya aktual belum dicatat"}

HEALTH = {"Green - On Track": "Hijau - Sesuai rencana", "Amber - At Risk": "Kuning - Berisiko",
          "Red - Critical or Delayed": "Merah - Kritis atau terlambat", "Gray - Not Started": "Abu-abu - Belum mulai"}

REASONS = ((r"^(CPI|SPI) unavailable$", r"\1 tidak tersedia"), (r"^forecast finish (\S+) after end date (\S+)$",
           r"prakiraan selesai \1 melewati tanggal akhir \2"), (r"^(\d+) escalation item\(s\)$", r"\1 hal perlu eskalasi"),
           (r"^no threshold breached$", "tidak ada ambang yang terlewati"), (r"^no status date$", "belum ada tanggal status"))

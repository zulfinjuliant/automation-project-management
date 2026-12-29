# Tutorial: satu proyek dari awal sampai tutup

Jalankan dari folder utama repositori. Setiap langkah menulis `project.json`, satu-satunya catatan keadaan proyek. Nama, angka dan tanggal di bawah hanya contoh: pakai data Anda sendiri.

## 1. Pilih rencana awal

```
python industries/energy-renewable/scripts/energy_renewable.py types
python industries/energy-renewable/scripts/energy_renewable.py new --type solar --lang id --id S-001 --name "PLTS atap" --start 2027-03-01 --save project.json
```

## 2. Cek posisi proyek

```
python engine/automation-project-management/scripts/pm.py next project.json
```

`next` menampilkan tahap, pemeriksaan yang belum lolos dan skill yang perlu dijalankan.

## 3. Inisiasi

Catat hanya yang disampaikan sponsor dan manajer proyek.

```
python core/project-initiation/scripts/project_initiation.py project.json --set "objectives=Memangkas tagihan listrik" --set "scope=Atap gedung produksi" --set "sponsor=Sponsor Contoh" --set "manager=Manajer Contoh" --by "Manajer Contoh" --save project.json --out out
```

## 4. Rencana dan baseline

Tampilkan rencananya dulu. Nama setelah `--baseline-approved-by` adalah orang yang menyetujui.

```
python core/project-planning/scripts/project_planning.py project.json --baseline-approved-by "Sponsor Contoh" --save project.json --out out
```

## 5. Catat progres

```
python core/project-execution/scripts/project_execution.py project.json --task 1.1 --percent 50 --date 2027-03-12 --by "Manajer Contoh" --status-date 2027-03-19 --save project.json
```

## 6. Jalankan siklus pemantauan

```
python core/project-monitoring/scripts/project_monitoring.py project.json --out out --lang id
```

Baca `out/summary.md`. Pesan di `out/notifications/` adalah draf; orang yang mengirimnya. Ringkasan dan draf berbahasa Indonesia. Dashboard, Gantt dan Excel masih berbahasa Inggris.

## 7. Kendalikan perubahan

```
python core/project-control/scripts/project_control.py project.json --what-if 1.1:10
python core/project-control/scripts/project_control.py project.json --new "Tambah kapasitas panel" --by "Klien Contoh" --delay 1.1:5 --save project.json
```

## 8. Tutup

Perintah ini keluar dengan kode 1 selama masih ada pekerjaan yang belum selesai.

```
python core/project-closure/scripts/project_closure.py project.json --out out
```

Penerimaan hasil dan penutupan proyek diputuskan oleh orang yang berwenang.

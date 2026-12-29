# FactoryLens Workshop 1.1

[**Unduh ZIP lengkap**](https://github.com/aaariel18/factorylens/raw/main/workshop/1.1/FactoryLens-Workshop-1.1.zip) · [Panduan Edelweis](https://edelweis.my.id/2026/12/29/factorylens-workshop-aplikasi-web-laporan-cnc/?utm_source=github&utm_medium=referral&utm_campaign=workshop)

Simulasi satu mesin dengan Python 3.12 dan SQLite. Lima peran tanpa autentikasi. Gunakan data fiktif dan akses lokal saja. Tidak menyambung ke mesin atau kamera produksi.

![Ringkasan aplikasi](https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-workshop-management.webp)

1. Ekstrak ZIP ke folder baru. Buka terminal di folder yang berisi workshop.py.
2. Windows menjalankan `py -3.12 workshop.py`. Ubuntu menjalankan `python3 workshop.py`.
3. Buka http://127.0.0.1:8765 dan periksa SPK-052. Lihat [urutan latihan SPK-053](README.txt). Tekan Ctrl+C untuk berhenti.
4. Jalankan `python3 uji.py` untuk pemeriksaan otomatis. Pada Windows ganti python3 dengan py -3.12.

[connector.py](connector.py) membaca CSV V.2. [panel_replay.py](panel_replay.py) memutar ulang pesan teks panel dengan database simulasi terpisah. Semua masukan contoh tersedia di folder ini.

## Memeriksa video dengan bukti.py

Rilis 1.1 menambahkan [bukti.py](bukti.py). Aplikasi utama tetap bekerja tanpa FFmpeg. Pemeriksaan video menggunakan FFprobe. Untuk membuat contoh AVI, gunakan FFmpeg. Jalankan Workshop sekali sebelum pemeriksaan agar database latihan tersedia.

```sh
ffmpeg -n -f lavfi -i testsrc2=size=320x180:rate=10 -t 3 -c:v mjpeg -threads 1 contoh.avi
python3 bukti.py SPK-052 contoh-v2.csv contoh.avi
```

Di Windows ganti `python3` dengan `py -3.12`. Hasil contoh menunjukkan 30 frame dan TAHAN karena data UJI berasal dari mesin lain. Skrip hanya membaca database. Detail pengujian ada dalam [README.txt](README.txt).

## Seri asli di Edelweis

- [FactoryLens CNC: Monitoring Visual, Panel Operator, dan Wiper Kamera Berbasis ESP32](https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/?utm_source=github&utm_medium=referral&utm_campaign=factorylens)
- [FactoryLens CNC V.2 — Panduan Pemula Merekam Proses CNC dengan ESP32 dan Tapo C110](https://edelweis.my.id/2026/12/26/factorylens-cnc-v2-panduan-esp32-tapo-c110/?utm_source=github&utm_medium=referral&utm_campaign=factorylens)
- [FactoryLens CNC R3 untuk Pemula — Dari Uji Rekaman di Laptop ke Persiapan Ubuntu Server](https://edelweis.my.id/2026/12/28/factorylens-cnc-r3-server-rekaman-tanpa-laptop/?utm_source=github&utm_medium=referral&utm_campaign=factorylens)
- [FactoryLens Workshop — Membuat Aplikasi Web Laporan CNC dari Panel ESP32 sampai Dashboard Manajemen](https://edelweis.my.id/2026/12/29/factorylens-workshop-aplikasi-web-laporan-cnc/?utm_source=github&utm_medium=referral&utm_campaign=factorylens)

[SHA-256 paket](SHA256SUMS)

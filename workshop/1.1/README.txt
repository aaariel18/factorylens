FactoryLens Workshop 1.1 | Lab satu komputer
Gunakan Python 3.12 dengan sqlite3. Tidak perlu pip, Docker, atau internet.
Windows: py -3.12 workshop.py
Linux: python3 workshop.py
Buka http://127.0.0.1:8765 di komputer yang sama. Ctrl+C untuk keluar.
Pemilih peran hanya simulasi. Jangan masukkan data pribadi atau kode mesin asli.
Jangan buka port ke jaringan. Aplikasi tidak menggerakkan CNC dan tidak mengambil RTSP.
Semua waktu UTC. WIB = UTC + 7 jam. Kolom estimasi berasal dari detik jeda input manual.
SPK-052 memiliki jeda 360 detik. SPK-053 belum ada. Buat dengan kode 12.
Admin workshop > Buat SPK. Programmer CNC > Simpan revisi. Admin workshop > Setujui revisi.
Operator > isi kode 12 > Mulai > Tandai tahap. Setelah 10 detik Administrator > Simulasikan jeda 5 detik.
Operator > Selesai. Administrator > Catat tinjauan. Manajemen > pilih SPK dan ekspor.
Data kerja disimpan di latihan.sqlite3. Untuk latihan baru, hentikan proses dan ekstrak ZIP ke folder baru.
Perintah opsional Linux (Windows ganti python3 dengan py -3.12):
python3 uji.py
python3 connector.py contoh-v2.csv
python3 panel_replay.py < contoh-key.txt
PowerShell: Get-Content .\contoh-key.txt | py -3.12 panel_replay.py
Replay satu kasus tetap, memakai panel-lab.sqlite3 terpisah dan ID tetap agar tidak menggandakan sesi.
connector.py memeriksa CSV contoh V.2, tidak mengimpor ke produksi.
Tidak ada file program mesin aktif di paket ini.

Versi 1.1 | Pemeriksaan AVI dengan bukti.py
Gunakan Python 3.12. Dashboard tetap bisa dipakai tanpa FFmpeg.
Untuk latihan video, pastikan ffmpeg -version dan ffprobe -version berhasil.
1. Jalankan workshop.py sekali untuk membuat latihan.sqlite3. Hentikan dengan Ctrl+C.
2. Di folder hasil ekstraksi, buat pola uji lokal dengan perintah ini:
ffmpeg -n -f lavfi -i testsrc2=size=320x180:rate=10 -t 3 -c:v mjpeg -threads 1 contoh.avi
3. Windows PowerShell:
py -3.12 bukti.py SPK-052 contoh-v2.csv contoh.avi
Ubuntu:
python3 bukti.py SPK-052 contoh-v2.csv contoh.avi
4. Hasil normal contoh: 30 frame, 3 detik dan TAHAN. Profil 07 sama tetapi CNC-07 berbeda
dari CNC-01 dan status CSV UJI. SHA-256 dapat berbeda antar versi encoder.
5. Salin contoh-v2.csv sebagai salah.csv. Ubah kolom frame ke 29. Jalankan ulang
dengan salah.csv. Hasil yang benar adalah TINJAU.
Gunakan salinan AVI lokal pendek dan CSV dengan satu baris per nama video.
FFprobe membaca satu video dengan batas 120 detik. bukti.py hanya membaca database
dan tidak menghubungkan bukti otomatis. Cocokkan waktu dan identitas secara manual.
Jika FFprobe tidak ditemukan, periksa PATH dan buka ulang terminal.
Panduan https://edelweis.my.id/2026/12/29/factorylens-workshop-aplikasi-web-laporan-cnc/

FactoryLens Workshop 1.0 | Lab satu komputer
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

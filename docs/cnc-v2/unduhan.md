# STL, checksum dan video CAD

[← Daftar dokumen](README.md) · [Sumber Edelweis](https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/)

> Arsip teknis 26 Desember 2026. Prototipe belum lulus uji fisik. Gunakan PanelUSB 2.1.1 untuk operasi. Sketch diagnosis hanya untuk pelacakan masalah.

<div>
<a name="cetak-fl"></a><h2>10. STL, checksum dan video acuan</h2><p><b>Verifikasi digital P1.1 · 17 Desember 2026.</b> Checksum arsip, integritas ZIP dan 22 berkas STL cocok dengan manifest. Satu STL adalah acuan logam. Pilih tutup 09 atau 20, gunakan kupon 21 untuk opsi sadel. Jumlah berkas berbeda dari jumlah benda yang dicetak. Paket C110 ini tidak menetapkan ukuran dudukan rivet panel.</p><p>Ender 5 Plus · Periksa satuan dan skala 100% di slicer. Bandingkan panjang acuan dengan model, periksa kalibrasi probe dan batas gerak. Jika probe bermasalah atau kepala keluar batas, hentikan pencetakan. Uji kupon sebelum benda besar. Tinjau jembatan satu per satu. Gunakan tree support hanya bila dapat dilepas tanpa merusak alur kaca, lubang atau seal. Uji efek chamfer atau penyangga korban pada salinan desain yang diberi revisi baru. Jangan mengubah STL sumber tanpa memperbarui checksum.</p>
<div id="unduh-housing-wiper">
<h3>Download STL housing kamera C110 + mekanisme wiper</h3>
<p><strong>Satu ZIP untuk housing dan wiper:</strong> <code>FactoryLens-C110-P11-STL.zip</code> · revisi P1.1 · 661.989 byte. Paket sudah diperiksa isi dan SHA-256-nya pada 16 Desember 2026.</p>
<p><a href="https://drive.google.com/file/d/1VksaH3ihOfcp94wTEX8aQyB3wn7I3eA7/view?usp=drivesdk">Unduh ZIP STL housing kamera + wiper C110 P1.1</a></p>
<p>Di halaman Google Drive, tekan ikon <strong>Download / Unduh</strong>. Setelah selesai, <a href="unduhan.md#cek-arsip">cocokkan SHA-256</a>, ekstrak ZIP, lalu buka <code>C110/MULAI-DI-SINI.txt</code>. File cetak berada di folder <code>C110/STL/</code>.</p>
<ul>
<li><strong>Housing:</strong> panel depan 02 ×1, klip kaca 03 ×4, cincin bushing 06 ×1, bodi belakang 08 ×1, dudukan kamera 12 ×1, dan pilih <strong>satu</strong> tutup 09 atau 20 ×1.</li>
<li><strong>Wiper:</strong> pelat motor 10 ×1, spacer motor 11 ×4, engkol 13 ×1, batang penghubung 14 ×1, tuas poros 15 ×1, lengan wiper 16 ×1, penjepit karet 17 ×1, pelat microswitch 18 ×1, serta spacer switch 19 ×2.</li>
<li><strong>Semprotan:</strong> jepit nozzle 07 ×1. Karet, kaca, bushing, seal, poros, motor, microswitch, pompa, selang, nozzle dan pengikat merupakan komponen terpisah, bukan hasil cetak STL.</li>
</ul>
<p><strong>Jumlah akhir:</strong> 23 benda cetak terpasang untuk satu kamera. Nama file dengan akhiran <code>x4</code> atau <code>x2</code> menyatakan jumlah yang perlu dicetak; masing-masing file tetap berisi satu benda. Kupon 01, 04, 05 dan 21 tidak masuk jumlah benda terpasang. Mulai dari <a href="unduhan.md#ender-fl">kupon dan uji pas</a>, lalu lakukan <a href="housing.md#cek-kaca-02">pemeriksaan panel 02 sebelum memasang kaca</a>.</p>
<p><strong>SHA-256 ZIP:</strong><br><code>90021329db8ed46fc338d913c7f87de349937568b58cc5b47eac4950b258baeb</code></p>
<p><strong>Batas verifikasi:</strong> isi arsip dan checksum telah diperiksa; kecocokan komponen fisik, kekuatan, kebocoran dan penggunaan pada CNC belum disahkan. Ikuti koreksi urutan perakitan pada artikel jika berbeda dari README atau animasi lama.</p>
</div>
<aside><b>Status verifikasi.</b> Paket housing C110 P1.1 telah diunduh, diperiksa isinya dan dihitung ulang SHA-256-nya pada 16 Desember 2026; hasilnya cocok dengan nilai di artikel. Arsip OP1 belum diverifikasi ulang. ZIP latihan PanelUSB 2.1.1 sudah diunduh kembali dan cocok dengan SHA-256 di halaman ini. Folder proyek dapat diedit oleh pemegang tautan: checksum hanya berguna bila nilai pembanding dipercaya dan tidak diganti bersama arsip. Perubahan model/board memerlukan kupon dan pemeriksaan ukuran ulang.</aside>
<details><summary>Paket STL, program latihan, SHA-256 dan kupon cetak</summary>
<p>Untuk belajar merekam dengan laptop, cukup unduh <a href="unduhan.md#fl-latihan">program latihan</a>. Jika ingin mencetak, mulai dari <a href="unduhan.md#ender-fl">kupon uji Ender-5 Plus</a>. Ketuk gambar untuk melihat detailnya.</p>
<div><p><strong>Periksa setiap ZIP sebelum membukanya</strong></p><p>Folder Drive dapat diedit oleh siapa pun yang memiliki tautannya. <a href="unduhan.md#cek-arsip">Cocokkan 64 karakter SHA-256</a> sebelum mengekstrak ZIP. Jika satu karakter saja berbeda, hentikan dan jangan jalankan isinya.</p></div>
<div id="fl-op1"><p><strong>01 · Box operator OP1</strong></p><p>6 benda terpasang dan 1 kupon. Termasuk model OpenSCAD untuk mengubah lubang layar, pita dan gland.</p><a href="https://drive.google.com/file/d/1VpxUBQ8ScNVbcF3XTkxzTrjvVb7LswOu/view?usp=drivesdk">Unduh STL panel OP1</a><p><strong>SHA-256</strong><br/>FactoryLens-OP1-STL.zip</p><code>aa0f9d611c6b9359c6d128f911b287b69ccabff230514bac78b1fb0ec2a2ad91</code></div>
<div id="fl-c110"><p><strong>02 · Housing C110 P1.1</strong></p><p>23 benda terpasang. Pilih tutup 09 atau 20. Periksa <a href="housing.md#cek-kaca-02"><strong>lubang di bawah kaca</strong></a> sebelum mencetak seri lengkap. Uji ini mendahului langkah pemasangan kaca di ZIP dan video.</p><a href="unduhan.md#unduh-housing-wiper">Buka unduhan housing + wiper di atas</a><p><strong>SHA-256</strong><br/>FactoryLens-C110-P11-STL.zip</p><code>90021329db8ed46fc338d913c7f87de349937568b58cc5b47eac4950b258baeb</code></div>
<div id="fl-latihan"><p><strong>03 · Program latihan PanelUSB 2.1.1</strong></p><p>Unggah PanelUSB saja untuk wiper, pompa, SW1, LED dan rekaman. ZIP mencakup ilustrasi panel terbuka, panduan kalibrasi, servis.py, rekam.py, requirements.txt, empat sketch tambahan, panduan dan log kompilasi. Cocokkan SHA-256 sebelum membuka berkas.</p><a href="https://github.com/aaariel18/factorylens/raw/main/docs/cnc-v2/FactoryLens-PanelUSB-2.1.1.zip">Unduh ZIP PanelUSB 2.1.1</a><p><strong>SHA-256</strong><br/>FactoryLens-PanelUSB-2.1.1.zip</p><code>4979cf180abe5a383c3f905d9629d1d03484ff5bd5bd6550c0c5200ac12bab75</code></div>
<a name="cek-arsip"></a><h3>Cara membandingkan SHA-256</h3>
<ol><li>Simpan ZIP di satu folder lokal sebelum mengekstraknya.</li>
<li>Buka terminal di folder tersebut.</li>
<li>Jalankan baris yang sesuai dengan nama berkas pada sistem Anda.</li>
<li>Bandingkan hasil dengan SHA-256 di kartu unduhan. Huruf besar dan kecil bernilai sama.</li>
<li>Ekstrak hanya arsip yang cocok.</li>
<li>Buka <code>MULAI-DI-SINI.txt</code> di dalam folder hasil ekstraksi.</li></ol><p>Pilih sistem operasi Anda. Tombol <strong>Salin kode</strong> menyalin seluruh blok. Baris panjang akan terlipat di layar ponsel. Jika hanya memerlukan satu berkas, salin perintahnya saja.</p>
<details><summary><strong>Windows · PowerShell</strong></summary><pre><code>Get-FileHash -Algorithm SHA256 .\FactoryLens-OP1-STL.zip | Format-List
Get-FileHash -Algorithm SHA256 .\FactoryLens-C110-P11-STL.zip | Format-List
Get-FileHash -Algorithm SHA256 .\FactoryLens-PanelUSB-2.1.1.zip | Format-List</code></pre></details>
<details><summary><strong>Linux · Terminal</strong></summary><pre><code>sha256sum FactoryLens-OP1-STL.zip
sha256sum FactoryLens-C110-P11-STL.zip
sha256sum FactoryLens-PanelUSB-2.1.1.zip</code></pre></details>
<details><summary><strong>macOS · Terminal</strong></summary><pre><code>shasum -a 256 FactoryLens-OP1-STL.zip
shasum -a 256 FactoryLens-C110-P11-STL.zip
shasum -a 256 FactoryLens-PanelUSB-2.1.1.zip</code></pre></details>
<div><p><strong>Jeda · Nama file dan sidik digital cocok?</strong></p><p>Gunakan arsip individual. Jika ingin melihat susunannya, buka <a href="https://drive.google.com/drive/folders/1N-Mvl0CHdlMZee36UP_HqrvhDmeQuo6i">folder proyek FactoryLens</a> tanpa mengubah isinya.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Pastikan browser tidak menambahkan “(1)” pada nama unduhan. Periksa file ZIP asli, bukan ZIP baru buatan Drive saat mengunduh seluruh folder. Jika hasil masih berbeda, hentikan proses dan laporkan nama arsip serta hash yang Anda dapatkan.</p></details></div>
<a name="pra-cetak"></a><h3>Prasyarat sebelum merakit</h3>
<ul><li><strong>Meja kerja.</strong> Sediakan area kering dengan pencahayaan baik dan baki cairan di meja terpisah. Biarkan CNC di luar rangkaian uji.</li>
<li><strong>Alat.</strong> Siapkan jangka sorong, multimeter berprobe terisolasi, obeng, kunci pas, tap tangan M3, tang potong, pengupas kabel, tang krimp sesuai konektor, kacamata pelindung dan label. Sediakan solder beserta ventilasi jika modul belum memakai header.</li>
<li><strong>Elektronik.</strong> Siapkan kabel USB data, ESP32 klasik 38 pin, MCP23017, OLED SSD1306 I²C 128 × 64 berlogika 3,3 V dan keypad 3 × 4. Lengkapi <a href="bom.md#bom-final">daftar perangkat satu sel</a> sesuai tahap yang diuji.</li>
<li><strong>Perangkat lunak.</strong> Gunakan Arduino IDE 2.x, Cura 5.x dan VLC 3.x. Siapkan aplikasi Tapo untuk akun kamera lokal. Python 3.12 diperlukan untuk latihan perekam. OpenSCAD 2021.01 atau yang lebih baru hanya diperlukan bila mengubah desain.</li>
<li><strong>Printer.</strong> Siapkan Ender-5 Plus dengan nozzle 0,4 mm dan profil material PETG yang sudah sesuai dengan hotend serta permukaan cetak. Periksa kondisi nozzle, kerataan bed dan offset Z menggunakan prosedur printer Anda.</li></ul>
<a name="ender-fl"></a><h3>Cetak kupon sebelum membuat komponen besar</h3>
<ol><li>Pilih profil <strong>Creality Ender-5 Plus</strong> di Cura.</li>
<li>Cocokkan volume kerja nominal 350 × 350 × 400 mm dengan konfigurasi aktual mesin.</li>
<li>Impor <code>P00_Kupon.stl</code> dalam milimeter.</li>
<li>Atur skala menjadi 100% pada semua sumbu.</li>
<li>Cocokkan hasil ukur yang ditampilkan slicer dengan 76 × 62 × 3 mm.</li>
<li>Pilih profil PETG yang sesuai dengan bahan Anda. Gunakan suhu dari profil yang terkalibrasi dan batas peralatan.</li>
<li>Atur tinggi lapisan awal percobaan menjadi 0,20 mm.</li>
<li>Atur jumlah dinding menjadi 4.</li>
<li>Atur lapisan atas dan bawah masing-masing menjadi 5.</li>
<li>Atur infill awal menjadi 35%.</li>
<li>Klik <strong>Slice</strong>.</li>
<li>Periksa <strong>Preview</strong> lapisan pertama dan bukaan. Pastikan jalur cetak bebas dari penjepit bed.</li>
<li>Simpan G-code hasil irisan khusus untuk mesin sendiri.</li>
<li>Cetak satu P00 dengan pengawasan.</li>
<li>Tunggu pelat dingin sesuai petunjuk material sebelum melepas kupon.</li>
<li>Coba jendela OLED, konektor pita dan ulir gland pada kupon.</li>
<li>Cetak kupon C110 nomor 01, 04 dan 05 satu per satu.</li>
<li>Tambahkan kupon 21 jika memilih tutup pompa 20.</li></ol>
<p><strong>Orientasi benda besar.</strong> Letakkan sisi belakang P01 dan 08 rata di bed. Arahkan saku kaca 02 ke atas. Lewati P05 untuk panel vertikal. Arahkan sadel 20 dan 21 ke atas. Periksa jembatan di lubang gland dan terowongan tali pada Preview. Tambahkan support lokal hanya bila diperlukan dan dapat dilepas. Dimensi acuan bodi 08 adalah 156 × 168 × 104 mm.</p>
<div><p><strong>Jeda · Semua komponen masuk tanpa dipaksa?</strong></p><p>Simpan kupon yang lulus. Catat filamen, orientasi dan setelan slicer. Lanjutkan ke cetak penuh setelah lubang dan sambungan cocok.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Untuk OP1, ubah winW, winH, tailW, tailH atau glandD di Panel_FactoryLens.scad. Setel part="P00", tekan F6 lalu ekspor STL baru. Setelah uji berhasil, ekspor P01 untuk perubahan gland atau P02 untuk perubahan layar dan slot. Hindari memperbesar model seluruhnya karena jarak antarbaut ikut berubah.</p></details></div>
<div><p><strong>Batas hasil yang sudah diperiksa</strong></p><p>Model sudah diperiksa secara digital untuk ukuran dan keutuhan mesh. Video memperlihatkan simulasi perakitan. Kecocokan fisik, kekuatan pengikat, ketahanan cipratan dan kelayakan di mesin harus diuji pada unit masing-masing. Tidak ada peringkat IP untuk prototipe ini.</p></div>
</details>
<details><summary>Video CAD panel dan housing dari desain terdahulu</summary><aside><b>Status verifikasi.</b> Animasi CAD, bukan video perakitan nyata. Wiring, jumlah driver, rail 12/5/3,3 V dan uji fisik mengacu R2 di atas; animasi dan file latihan lama tidak otomatis mengikuti revisi ini.</aside><a name="video-r2"></a><h2>Video CAD acuan perakitan</h2><p><b>Revisi dudukan.</b> Video panel lama menampilkan kaki meja. Untuk CNC 7 gunakan prosedur pelat belakang di <a href="panel.md#box-op1">bagian 5</a>. Animasi tidak menetapkan dimensi rivet.</p>
<p>Kedua video menggunakan animasi CAD dengan teks tanpa suara. Tekan jeda saat merakit. Satu adegan berlangsung 12 detik. Gunakan tautan MP4 untuk menonton layar penuh atau menyimpan video jika pemutar tidak muncul.</p>
<a name="video-op1"></a><h3>Panel OP1 · 11 adegan dalam 2 menit 12 detik</h3>
<figure><video aria-label="Perakitan OP1 dan sambungan ESP32" controls="controls" height="810" playsinline="playsinline" poster="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-OP1-Panel-Meja.jpg" preload="none" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-OP1.mp4" width="1440"></video><figcaption><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-OP1.mp4">Buka video panel ESP32 dan pengabelan · MP4</a></figcaption></figure>
<p><strong>00:00–00:36</strong>   Tentukan posisi panel, periksa kupon P00. Abaikan bagian dua kaki untuk panel vertikal.</p>
<p><strong>00:36–01:12</strong>   Lihat tray, orientasi ESP32 pada foto dan posisi layar serta keypad.</p>
<p><strong>01:12–01:36</strong>   Ikuti jalur SDA, SCL, sakelar parkir dan tujuh kontak keypad.</p>
<p><strong>01:36–02:12</strong>   Telusuri DRV8833, driver pompa, lampu dan cara menutup box.</p>
<p><a href="panel.md#box-op1">Ikuti petunjuk tertulis OP1</a>  ·  <a href="daya-gpio.md#gpio-r2">Cocokkan dengan foto modul</a></p>
<a name="video-c110"></a><h3>Housing C110 · 13 adegan dalam 2 menit 36 detik</h3>
<div><p><strong>Jeda sebelum adegan kaca</strong></p><p>Sebelum 00:36, lakukan <a href="housing.md#cek-kaca-02"><strong>uji mal pada panel 02</strong></a>. Untuk urutan pelat motor dan kaca, ikuti langkah tertulis 6B dan 6C. Animasi memperlihatkan letak komponen dan belum mencakup uji ini.</p></div><figure><video aria-label="Perakitan rumah C110, wiper dan semprotan" controls="controls" height="810" playsinline="playsinline" poster="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Urutan-Komponen.jpg" preload="none" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-C110-P11.mp4" width="1440"></video><figcaption><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-C110-P11.mp4">Buka video housing, wiper dan semprotan · MP4</a></figcaption></figure>
<p><strong>00:00–00:48</strong> Kenali tutup, kupon, poros dan seal. Tunda kaca asli sampai pengikat dan mal lulus uji.</p>
<p><strong>00:48–01:36</strong>   Rakit pelat TT, engkol, batang, lengan, karet dan sakelar parkir.</p>
<p><strong>01:36–02:12</strong>   Pilih posisi pompa, arahkan nozzle dan periksa kebocoran dengan tisu.</p>
<p><strong>02:12–02:36</strong>   Posisikan tray kamera dan lakukan pemeriksaan akhir.</p>
<p><a href="housing.md#rakit-c110">Ikuti petunjuk tertulis C110</a>  ·  <a href="unduhan.md#cetak-fl">Kembali ke paket unduhan</a></p>
<div><p><strong>Jeda · Kedua rakitan sudah lulus pemeriksaan meja?</strong></p><p>Catat versi file, ukuran hasil cetak, tegangan terukur dan hasil pemutaran video. Gunakan catatan itu untuk uji penerimaan.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Hentikan di langkah pertama yang gagal. Catat nomor adegan, ID komponen, hasil yang diharapkan dan hasil nyata. Saat meminta bantuan, sertakan foto terminal dalam keadaan tanpa daya. Tutupi kredensial dan identitas jaringan.</p></details></div>
</details>
<p><strong>Lanjutkan dari sinyal kamera</strong> · <a href="https://edelweis.my.id/2026/11/28/pipeline-kamera-rtsp-untuk-pengamatan-mesin/">Pipeline RTSP</a> · <a href="https://edelweis.my.id/2026/11/28/openvino-di-edge-mengukur-latensi-inferensi/">Pengukuran inferensi di edge</a> · <a href="https://edelweis.my.id/workbench/">Kembali ke Workbench</a></p><a href="https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/#fl-pintas">↑ Kembali ke pintasan</a>
</div>

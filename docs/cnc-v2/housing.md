# Housing C110, wiper dan pompa

[← Daftar dokumen](README.md) · [Sumber Edelweis](https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/)

> Arsip teknis 26 Desember 2026. Prototipe belum lulus uji fisik. Gunakan PanelUSB 2.1.1 untuk operasi. Sketch diagnosis hanya untuk pelacakan masalah.

<figure id="rakitan-c110"><a href="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-wiper-pompa-op1.webp"><img src="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-wiper-pompa-op1.webp" width="2560" height="1030" style="width:100%;height:auto" loading="lazy" alt="Housing Tapo C110 dengan wiper dan nozzle di atas kaca, reservoir, filter, pompa serta kabel SW1, TT dan P1 menuju panel ESP32."></a><figcaption>Ilustrasi 3D rakitan, bukan foto hasil uji. Ketuk untuk memperbesar. Empat klip menahan kaca. Poros ada di kanan dan nozzle di atas. Motor TT dan SW1 digeser agar kabel terlihat. Engkol dan sambungan mekanik di balik housing tidak ditampilkan.</figcaption></figure><p>Reservoir → filter → pompa P1 → nozzle. Arahkan air hanya ke kaca luar. Jauhkan selang dari motor, jalur listrik dan sapuan wiper. Uji kebocoran tanpa kamera dan elektronik. Pada panel, SW1 ke S33 dan GND, TT ke AOUT1/AOUT2, P1 positif ke B3 5 V dan negatif ke Drain Q1. Gunakan adaptor asli untuk kamera.</p>

<details><summary>Urutan rakit housing, wiper dan uji semprot</summary>
<a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Urutan-Komponen.jpg"><img src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Urutan-Komponen.jpg" loading="lazy" style="width:100%;height:auto" alt="Urutan tutup 20, bodi 08, panel depan 02, kaca, klip dan lengan wiper"/></a>
<ol><li>Uji pas bodi 08 dan panel 02. Pasang gasket, kaca dan empat klip 03 secara merata. Tempatkan nozzle 07 di atas. Periksa sisi kering sebelum memasukkan kamera.</li><li>Motor TT → engkol → batang penghubung → lengan 16. Pasang poros kanan dengan bushing dan seal. Hanya karet menyentuh kaca. Engkol berputar searah, batang mengubah putaran menjadi sapuan balik. Cam menekan SW1 di posisi parkir tanpa menjadikannya penahan mekanik.</li><li>Dengan daya dilepas, putar satu siklus penuh. Catat radius engkol, panjang batang antarpusat, sudut sapuan, celah dan lokasi parkir. Ubah satu ukuran per uji. Jika mengikat atau menutup pandangan, hentikan. Jangan mengatasi macet dengan memperpanjang timer.</li><li>Pasang reservoir lebih rendah dari elektronik, filter di sisi masuk dan klem di tiap port. Sediakan penampung dan jalur buang menjauhi kabel. Ikuti syarat perendaman atau pengisian awal pompa. Uji pada ketinggian dan panjang selang sebenarnya tanpa kamera atau panel di area basah. Ukur volume per waktu dan cek apakah semprotan membasahi seluruh lintasan. Debit tanpa nozzle tidak membuktikan tekanan. Jika gagal, evaluasi pompa diafragma lalu hitung ulang daya dan driver.</li><li>Pasang ulang hanya setelah kering. Verifikasi RPM berbeban, kemampuan bergerak dan waktu kembali ke SW1. Bilas serpihan sebelum menyapu. Hentikan bila bocor, karet menyeret serpihan atau bilah gagal parkir.</li></ol>
<p>Ukuran final, gaya tekan karet, kecocokan cairan, dudukan blind rivet dan ruang gerak harus diverifikasi pada unit fisik. Ilustrasi tidak menentukan titik bor.</p></details>

<div>
<a name="bagian-5"></a><h2>6. Housing, wiper dan sirkuit cairan</h2><p><b>Kecepatan wiper:</b> motor TT referensi dapat berputar jauh lebih cepat daripada kebutuhan sapuan. RPM aktual dan gaya karet belum terukur. Jika terlalu cepat, evaluasi rasio gearbox/geometri serta pengendalian yang tetap mempunyai torsi start; menurunkan PWM saja belum membuktikan motor bisa start atau tidak macet. Uji tanpa kaca/kamera sebelum memilih parameter.</p><figure><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-R2-mekanisme-wiper.png"><img alt="Skema mekanisme kamera: motor TT, linkage, microswitch parkir, kaca luar, reservoir, filter, pompa dan nozzle" decoding="async" height="930" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-R2-mekanisme-wiper.png" width="1022"/></a><figcaption>Skema tata letak konseptual R2; ukuran, jalur mekanik dan fit modul harus diverifikasi pada unit fisik. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-R2-mekanisme-wiper.png">Perbesar gambar</a></figcaption></figure>
<aside><b>Status verifikasi.</b> Panduan komponen 02/08/12–22 dan gambar STL berikut adalah acuan desain yang sudah ada. Geometri, kecocokan poros/motor/kaca/seal, jumlah cetak dan clearance mesin BELUM TERVERIFIKASI ulang. Ilustrasi bukan foto perakitan nyata dan tidak membuktikan rating IP.</aside>
<h3>Persyaratan mekanik R2 sebelum motor diberi daya</h3><div aria-label="Tabel teknis; geser mendatar jika diperlukan"><table><thead><tr><th scope="col">Bagian</th><th scope="col">Pemeriksaan dan hasil lulus</th></tr>
</thead><tbody><tr><td>Motor + linkage</td><td>Motor berada di sisi kering. Putar engkol manual satu siklus penuh; tidak ada dead-center yang terkunci, tabrakan, atau gaya memuntir dudukan. Torsi/RPM dan radius engkol diputuskan dari uji beban nyata.</td></tr>
<tr><td>Parkir</td><td>Cam mengaktifkan SW1 tanpa menekannya sebagai hard-stop. Firmware harus meninggalkan park awal lalu mencari tepi park berikutnya; timeout wajib bila kabel/switch gagal.</td></tr>
<tr><td>Poros + kaca</td><td>Bushing menahan poros, seal mencegah rembes. Wiper hanya karet menyentuh kaca luar. Jangan mengandalkan lubang cetak sebagai bearing/seal; uji mal kaca dan jalur baut sebelum kaca asli.</td></tr>
<tr><td>Cairan</td><td>Reservoir terpisah lebih rendah dari elektronik; filter sebelum pompa; port mengikuti label. Clamp, anti-sifon bila perlu, drip loop dan drain diarahkan ke baki/area yang disetujui.</td></tr>
<tr><td>Nozzle + chip</td><td>Basahi/bilas sebelum menyapu chip aluminium. Semprot kaca pelindung, bukan lensa kamera, seam, poros atau konektor. Material cairan disetujui untuk coating dan seal.</td></tr>
<tr><td>Mesin CNC</td><td>Tidak masuk travel sumbu, area tool change, pintu atau pandangan operator. Ukur seluruh envelope gerak dengan prosedur dan personel mesin; bracket tidak hanya mengandalkan perekat/cetakan referensi.</td></tr>
</tbody></table></div>
<details open=""><summary>Detail komponen cetak, uji kaca, dan urutan perakitan housing</summary>
<p>Mulai dengan kupon dan uji pas tanpa daya. <a href="housing.md#cek-kaca-02"><strong>Periksa titik baut di bawah kaca</strong></a> sebelum memasang kaca asli. Lakukan uji rembes saat rumah kamera masih kosong. Masukkan kamera setelah seluruh bagian kering.</p>
<p><a href="unduhan.md#cetak-fl">Unduh C110 P1.1</a>  ·  <a href="housing.md#rakit-c110">Ikuti perakitan</a>  ·  <a href="housing.md#bilas-c110">Lihat semprotan</a>  ·  <a href="unduhan.md#video-c110">Tonton video</a></p><figure><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Urutan-Komponen.jpg"><img alt="Tutup 20, bodi 08, panel 02, kaca, empat klip 03 dan lengan wiper ditampilkan terpisah sesuai orientasi perakitan." decoding="async" height="1060" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Urutan-Komponen.jpg" width="1480"/></a><figcaption><strong>Dari kiri ke kanan.</strong> Tutup 20 berwarna jingga, bodi 08, panel 02, kaca berwarna biru muda, klip 03 dan lengan 16. Jarak antarbagian sengaja direnggangkan. Beberapa pengikat dan komponen internal tidak ditampilkan. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Urutan-Komponen.jpg">Perbesar gambar</a></figcaption></figure>
<figure><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Tampak-Depan.jpg"><img alt="Tampak depan panel 02 tanpa kamera. Penjepit nozzle 07 di atas, empat klip 03 di tepi kaca dan lengan 16 menuju kiri." decoding="async" height="1180" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Tampak-Depan.jpg" width="1180"/></a><figcaption><strong>Patokan sisi depan.</strong> Posisikan penjepit nozzle 07 di atas. Empat klip 03 berada di sudut kaca. Poros wiper ada di kanan Anda. Lengan 16 mengarah ke kiri pada contoh posisi ini. Kamera dilepas agar bukaan terlihat. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Tampak-Depan.jpg">Perbesar gambar</a></figcaption></figure>
<div>
<p><strong>Angka cetak untuk satu unit</strong></p>
<p><strong>16 tipe terpilih · 23 benda cetak final</strong>. Cetak 01, 04 dan 05 untuk uji. Tambahkan kupon 21 bila memilih tutup 20. Pilih satu di antara 09 dan 20.</p>
</div>
<h3>Peta komponen yang dicetak</h3>
<p>Cocokkan bentuk setiap komponen dengan nama file pada daftar cetak. Ukuran gambar berbeda agar komponen kecil mudah dikenali. Gunakan angka di slicer untuk mengukur. Tutup 20 ditunjukkan terpisah pada <a href="housing.md#bilas-c110">pilihan dudukan pompa</a>.</p>
<figure>
<a href="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-peta-komponen-housing-zoom.png"><img alt="Diagram STL housing kamera dan dudukan FactoryLens; setiap komponen diperbesar individual dengan kode part dan jumlah cetak." decoding="async" height="1658" src="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-peta-komponen-housing-zoom.png" width="1800"/></a>
<figcaption><strong>Kelompok housing dan dudukan.</strong> Setiap komponen diperbesar di panel masing-masing agar bentuknya mudah dibaca. Gambar tidak menunjukkan perbandingan skala antarpart; ukuran fisik tetap mengikuti file STL. Jumlah per kartu adalah kebutuhan satu rakitan. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-peta-komponen-housing-zoom.png">Perbesar gambar</a></figcaption>
</figure>
<figure>
<a href="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-peta-komponen-wiper-zoom.png"><img alt="Diagram STL mekanisme wiper dan nozzle FactoryLens; setiap komponen diperbesar individual dengan kode part dan jumlah cetak." decoding="async" height="1658" src="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-peta-komponen-wiper-zoom.png" width="1800"/></a>
<figcaption><strong>Kelompok mekanisme wiper dan nozzle.</strong> Setiap komponen diperbesar di panel masing-masing agar bentuknya mudah dibaca. Gambar tidak menunjukkan perbandingan skala antarpart; ukuran fisik tetap mengikuti file STL. Karet blade, motor gearbox TT, microswitch, nozzle, selang, dan baut adalah hardware terpisah yang tidak tercetak sebagai bagian STL ini. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/factorylens-c110-peta-komponen-wiper-zoom.png">Perbesar gambar</a></figcaption>
</figure>
<a name="fl-daftar-cetak"></a><h3>Daftar cetak per komponen</h3>
<div>
<div><div>1 × cetak</div><div><code>02_Panel_depan.stl</code><br/><span>Panel muka housing</span></div></div>
<div><div>4 × cetak</div><div><code>03_Klip_kaca_x4.stl</code><br/><span>Penahan kaca/window</span></div></div>
<div><div>1 × cetak</div><div><code>06_Cincin_bushing_dalam.stl</code><br/><span>Cincin bushing pivot</span></div></div>
<div><div>1 × cetak</div><div><code>07_Jepit_nozzle.stl</code><br/><span>Penjepit nozzle; nozzle dan selang terpisah</span></div></div>
<div><div>1 × cetak</div><div><code>08_Bodi_belakang_L25.stl</code><br/><span>Bodi utama dan antarmuka bracket L25</span></div></div>
<div><div>1 × pilihan</div><div><code>09_Tutup_servis_kanan.stl</code><br/><span>Tutup standar untuk pompa terpisah. Lewati jika mencetak 20.</span></div></div>
<div><div>1 × pilihan</div><div><code>20_Tutup_servis_dudukan_pompa.stl</code><br/><span>Tutup pengganti 09 dengan dua sadel di sisi luar. Cetak hanya jika memilih pompa di tutup.</span></div></div>
<div><div>1 × cetak</div><div><code>10_Pelat_motor_TT.stl</code><br/><span>Pelat dudukan gearbox TT</span></div></div>
<div><div>4 × cetak</div><div><code>11_Spacer_motor_30mm_x4.stl</code><br/><span>Spacer motor, empat buah</span></div></div>
<div><div>1 × cetak</div><div><code>12_Dudukan_kamera_geser.stl</code><br/><span>Dudukan kamera yang dapat digeser</span></div></div>
<div><div>1 × cetak</div><div><code>13_Engkol_TT_12.stl</code><br/><span>Engkol pada poros gearbox</span></div></div>
<div><div>1 × cetak</div><div><code>14_Batang_penghubung_54.stl</code><br/><span>Batang linkage penghubung</span></div></div>
<div><div>1 × cetak</div><div><code>15_Tuas_poros_22.stl</code><br/><span>Tuas pada poros pivot wiper</span></div></div>
<div><div>1 × cetak</div><div><code>16_Lengan_wiper.stl</code><br/><span>Lengan wiper</span></div></div>
<div><div>1 × cetak</div><div><code>17_Penjepit_karet.stl</code><br/><span>Penjepit karet blade</span></div></div>
<div><div>1 × cetak</div><div><code>18_Pelat_microswitch.stl</code><br/><span>Pelat pemasangan microswitch</span></div></div>
<div><div>2 × cetak</div><div><code>19_Spacer_switch_x2.stl</code><br/><span>Spacer microswitch, dua buah</span></div></div>
</div>
<p><strong>Hitung ulang 23 benda.</strong> Nama yang berakhir x4 atau x2 menyatakan jumlah akhir per rakitan. Setiap file berisi satu benda. Cetak 03 dan 11 masing-masing empat kali, 19 dua kali dan komponen terpilih lainnya sekali. Kupon dan referensi L25 di luar hitungan.</p>
<h3>Kupon untuk satu housing</h3>
<ul><li><strong>01 × 1</strong> · Periksa pola lubang 56 × 60 mm pada referensi adaptor L25 berukuran 72 × 80 mm.</li>
<li><strong>04 × 1</strong> · Uji poros D gearbox TT. Bukaan nominal 5,56 mm dengan jarak sisi datar 3,90 mm.</li>
<li><strong>05 × 1</strong> · Coba bushing Ø luar 6 mm dan seal Ø luar 8 mm menggunakan poros Ø4 mm.</li>
<li><strong>21 × 1 bila memakai 20</strong> · Periksa sadel pompa dan lintasan tali pengikat.</li></ul>
<div><p><strong>Periksa folder sebelum mencetak</strong></p><p>Gunakan STL/04_Uji_Dshaft_TT.stl untuk poros TT. Berkas 04 di folder Referensi menunjukkan bentuk adaptor aluminium. Jangan memakai cetakan referensi sebagai penyangga beban tanpa penilaian mekanis.</p></div>
<a name="rakit-c110"></a><h3>6A. Siapkan komponen yang tidak dicetak</h3>
<p>Letakkan panel 02 di atas alas lunak. Hadapkan saku kaca ke arah Anda dan posisikan penjepit nozzle di atas. Bukaan servis bodi 08 kini ada di kiri Anda. Saat melihat dari belakang, sisinya terbalik. Cocokkan empat lubang tutup dengan bukaan, meskipun nama file 09 menyebut “kanan”.</p>
<ul><li>Satu kamera Tapo C110 beserta catu dan kabel aslinya, satu motor gearbox TT, satu microswitch mekanis dan satu rangkaian semprot.</li>
<li>Satu kaca halus 106 × 96 × 3 mm dengan tepi aman, gasket tepi kaca, gasket tutup dan gasket panel. Minta pemasok kaca menyiapkan potongan sesuai hasil pengukuran saku 02.</li>
<li>Dua bushing 4 × 6 × 5 mm dan satu seal 4 × 8 × 3 mm. Urutan angka menunjukkan diameter dalam, diameter luar, lalu tinggi.</li>
<li>Satu poros halus Ø4 mm. Siapkan panjang awal 35–45 mm dan tentukan ukuran akhir dari tumpukan komponen.</li>
<li>Satu karet wiper sepanjang 64 mm, lebar 8–10 mm, tebal 1–1,5 mm, serta tiga pengikat M2,5 untuk penjepit.</li>
<li>Dua pivot M3 beserta ring dan mur pengunci. Siapkan juga pengikat M3 untuk klip, pelat, tray, panel, tutup dan sakelar. Ukur tebal tumpukan serta kedalaman setiap lubang.</li>
<li>Dua tali untuk kaki kamera, dua tali untuk motor, gland sesuai lubang Ø12,2 mm, serta dua tali pompa jika menggunakan tutup 20.</li>
<li>Satu adaptor aluminium L25 yang teruji, lengkap dengan baut dan ring. Periksa pola lubang menggunakan kupon 01.</li></ul>
<div><p><strong>Dua pilihan untuk satu pompa</strong></p><p>Untuk percobaan pertama, pilih tutup 09 dan tempatkan pompa pada dudukan kering di luar housing. Tutup 20 menambah dua sadel V di sisi luar. Pilihan ini membutuhkan uji kupon 21, uji posisi dua tali dan pemeriksaan beban pada tutup. File 07 hanya menjepit nozzle.</p></div>
<a name="cek-kaca-02"></a><h3>6B. Periksa pengikat, poros dan kaca</h3><div><p><strong>Jeda sebelum memasang kaca</strong></p><p>Satu lubang pelat motor 10 berada di bawah tepi kaca pada panel 02. Kepala baut atau ring yang menonjol bisa menekan kaca. Lakukan pemeriksaan ini lebih dulu saat mengikuti video maupun petunjuk dalam ZIP P1.1.</p></div><figure><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Uji-Kaca-02.png"><img alt="Tampak sisi kaca panel 02. Satu pusat lubang pelat motor berada 98 mm dari kiri dan 115 mm dari atas, 3 mm di dalam batas bawah kaca." decoding="async" height="1440" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Uji-Kaca-02.png" width="1200"/></a><figcaption><strong>Lingkaran merah menunjukkan pusat lubang.</strong> Ukur 98 mm dari sisi kiri luar panel dan 115 mm dari tepi atas. Pada model dengan kaca tepat di tengah, pusat lubang berada 3 mm dari tepi bawah kaca. Angka ini menunjukkan lokasi lubang, bukan jarak bebas kepala baut. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Uji-Kaca-02.png">Perbesar gambar</a></figcaption></figure>
<h4>Uji dengan mal pengganti kaca</h4>
<p>Siapkan potongan plastik datar berukuran 106 × 96 × 3 mm. Gunakan mal ini untuk memeriksa ruang sebelum memesan kaca. Lepaskan kamera, motor dan semua sumber daya.</p>
<ol>
<li>Letakkan keempat spacer 11 di belakang panel 02.</li>
<li>Sejajarkan empat lubang pelat 10 dengan spacer.</li>
<li>Pasang keempat pengikat beserta ring yang akan Anda pakai untuk uji pas.</li>
<li>Periksa apakah ada pengikat yang menonjol ke saku kaca pada titik merah.</li>
<li>Jika tidak ada tonjolan yang menghalangi, letakkan gasket di keliling saku.</li>
<li>Turunkan mal ke saku tanpa menekan bagian tengah.</li>
<li>Sorot sisi bawah mal dengan senter untuk memeriksa celah di dekat baut.</li>
</ol><div><p><strong>Lulus jika mal rata dan bebas dari pengikat</strong></p><p>Bila mal terangkat, bergoyang atau menyentuh pengikat, hentikan perakitan. Jangan memaksa klip, mengebor kaca atau menghilangkan salah satu baut. Tata letak pengikat perlu ditinjau dan diuji ulang sebelum melanjutkan.</p></div>
<p>Angkat mal. Simpan gasket dan pengikat sebagai satu set. Jika perlu membongkar pelat untuk memasang poros, ulangi uji mal setelah pelat terpasang kembali.</p>
<h4>Pasang poros dan periksa putarannya</h4>
<ol><li>Masukkan satu bushing dari sisi belakang panel 02.</li><li>Masukkan bushing kedua ke cincin 06.</li><li>Masukkan seal dari sisi kaca sesuai arah bibir yang ditentukan produsennya.</li><li>Selipkan poros Ø4 mm sebagai pemandu agar kedua bushing segaris.</li><li>Pasang cincin 06 pada bagian dalam panel.</li><li>Putar poros perlahan dengan tangan.</li></ol>
<div><p><strong>Jeda · Apakah poros berputar ringan?</strong></p><p>Jika poros terasa seret, periksa keselarasan cincin 06 dan ukuran cetak dengan kupon 05. Pastikan pelat 10 dapat terpasang tanpa menekan cincin.</p></div>
<a name="rakit-wiper"></a><h3>6C. Hubungkan motor TT ke bilah wiper</h3>
<div><p><strong>Tandai pusat poros sebelum membalik panel</strong></p><p>Dari sisi kaca dengan nozzle di atas, gunakan pusat poros wiper sebagai titik nol. Target awal pusat poros TT berada <strong>54 mm ke kiri dan 26 mm ke bawah</strong>. Dari belakang, tandai 54 mm ke kanan dan 26 mm ke bawah. Verifikasi posisi pada slot pelat dan ukuran motor fisik. Jangan mengebor berdasarkan gambar perspektif.</p></div>
<h4>Pasang motor dan pelat di sisi dalam</h4>
<ol><li>Lepaskan catu motor.</li><li>Pastikan empat spacer 11 setinggi 30 mm berada di posisi yang sudah diuji.</li><li>Sejajarkan kembali pelat 10 jika sebelumnya dilepas.</li><li>Posisikan gearbox pada sisi pelat yang menghadap panel dengan poros mengarah ke muka.</li><li>Sejajarkan pusat poros dengan tanda yang dibuat tadi.</li><li>Ikat motor melalui slot tanpa menekan rumah gearbox.</li><li>Kencangkan pelat pada keempat spacer.</li></ol>
<h4>Periksa kembali ruang kaca</h4>
<ol><li>Ulangi <a href="housing.md#cek-kaca-02">pemeriksaan dengan mal</a> pada susunan akhir pelat, pengikat dan gasket.</li><li>Angkat mal jika seluruh pemeriksaan lulus.</li><li>Pastikan gasket tetap rata di sekeliling saku.</li><li>Dudukkan kaca tanpa menekan bagian tengahnya.</li><li>Pasang empat klip 03 dengan kaki penjepit menghadap tepi kaca.</li><li>Kencangkan pengikat sedikit demi sedikit secara menyilang. Gunakan M3 × 8 hanya jika kedalaman lubang cocok.</li></ol><div><p><strong>Jeda · Poros berputar ringan dan kaca duduk rata?</strong></p><p>Lanjut jika kaca tidak bergeser, gasket rata dan poros tetap bebas setelah semua klip terpasang.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Longgarkan klip bila kaca melentur. Jika poros seret, periksa keselarasan cincin 06 dan diameter hasil cetak kupon 05. Ganti kaca retak sebelum melanjutkan.</p></details></div>
<h4>Sambungkan lengan dan karet wiper</h4><ol><li>Pasang engkol 13 pada poros D yang sudah lulus uji 04.</li><li>Hubungkan salah satu ujung batang 14 ke engkol 13 memakai pivot M3 pertama.</li><li>Hubungkan ujung lainnya ke tuas 15 memakai pivot M3 kedua.</li><li>Kunci tuas 15 pada ujung dalam poros wiper.</li><li>Posisikan lengan 16 pada ujung luar poros yang sama.</li><li>Letakkan karet di antara lengan 16 dan penjepit 17.</li><li>Kencangkan tiga pengikat M2,5 dengan bibir karet tetap bebas.</li><li>Telusuri lintasan satu siklus secara manual dengan engkol dilepas dari gearbox bila poros motor sulit diputar.</li><li>Pasang pelat 18 menggunakan dua spacer 19.</li><li>Atur microswitch agar kontak berubah tepat di ujung parkir tanpa menjadi ganjal mekanis.</li><li>Periksa pembacaan P33 melalui <a href="wiring.md#status-r2">latihan sakelar parkir</a>.</li></ol>
<div><p><strong>Jeda · Urutannya PARKIR → LEPAS → PARKIR?</strong></p><p>Hanya karet yang boleh menyentuh kaca. Kedua pivot harus bebas bergerak tanpa menyentuh klip, tepi, kabel atau kamera.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Pisahkan sambungan 14 untuk menemukan titik macet. Periksa jarak pusat poros, posisi lengan dan ring pivot. Periksa NO dan COM jika status tidak berubah. Jangan memaksa gearbox atau menguji rakitan penuh dengan pulsa motor bebas.</p></details></div>
<a name="bilas-c110"></a><h3>6D. Pasang pompa dan arahkan semprotan</h3><p><strong>Pilih satu tutup sesuai posisi pompa.</strong> Keduanya memakai bukaan servis yang sama. Jangan menumpuk 09 dan 20.</p><div><figure><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Tutup-09.jpg"><img alt="Rumah C110 dengan bodi 08, tutup rata 09 di kiri, empat klip, penjepit nozzle di atas dan poros wiper di kanan." decoding="async" height="1050" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Tutup-09.jpg" width="1280"/></a><figcaption><strong>09 · Pompa terpisah.</strong> Mulai dari tutup rata ini jika pompa sudah mempunyai dudukan sendiri. Bodi 08 tetap sama. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Tutup-09.jpg">Perbesar gambar</a></figcaption></figure><figure><a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Sadel-20.jpg"><img alt="Dua sadel berbentuk V pada tutup servis 20 terletak di luar sisi kiri rumah kamera, dilihat dari arah kaca." decoding="async" height="1010" src="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Sadel-20.jpg" width="1180"/></a><figcaption><strong>20 · Pompa di sisi luar.</strong> Dua sadel V terdapat di sisi kiri dari arah kaca. Cetak kupon 21 terlebih dahulu. Pastikan kedua tali dapat menahan badan pompa. <a href="https://edelweis.my.id/wp-content/uploads/2026/12/FactoryLens-STL-C110-Sadel-20.jpg">Perbesar gambar</a></figcaption></figure></div>
<ol><li>Tempatkan reservoir stabil di baki penampung.</li>
<li>Pasang tutup 09 jika pompa berada pada dudukan terpisah.</li>
<li>Jika memilih 20, ukur dua bidang silinder yang boleh diikat. Jarak pusat sadel awal 28 mm dan lebar sadel 36 mm.</li>
<li>Untuk tutup 20, letakkan bantalan antiselip pada kedua sadel.</li>
<li>Untuk tutup 20, kencangkan badan pompa menggunakan dua tali melalui terowongan tanpa menutup port, ventilasi atau terminal.</li>
<li>Pasang penjepit 07 pada sisi atas panel.</li>
<li>Kunci nozzle di penjepit 07.</li>
<li>Sambungkan reservoir ke masukan filter.</li>
<li>Sambungkan keluaran filter ke IN pompa.</li>
<li>Sambungkan OUT pompa ke nozzle.</li>
<li>Arahkan nozzle ke jalur sapuan pada kaca.</li>
<li>Pisahkan jalur selang dan kabel.</li></ol>
<p>Jika jarak tali tidak sesuai, biarkan folder <code>STL</code> di samping <code>Dudukan_pompa.scad</code>. Ubah <code>jarak_sabuk</code> dalam OpenSCAD. Pilih <code>mode="kupon"</code> untuk menguji bentuk sadel tunggal atau <code>mode="tutup"</code> untuk menilai jarak dua sadel. Tekan F6 sebelum mengekspor ulang.</p>
<div><p><strong>Jeda · Kedua tali menahan pompa tanpa menekan kepala atau terminal?</strong></p><p>Kendurkan selang di dekat port agar tarikan selang tidak memutar pompa.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Jika satu area ikat jatuh di sambungan kepala atau terminal, gunakan 09 dan letakkan pompa di dudukan terpisah. Jangan mengandalkan satu kupon untuk membuktikan kecocokan dua sadel.</p></details></div>
<h3>6E. Buktikan kaca tetap kering di sisi dalam</h3>
<ol><li>Keluarkan semua elektronik dan motor dari area uji rembes.</li>
<li>Letakkan tisu kering di sisi dalam kaca, dekat poros dan jalur kabel.</li>
<li>Pasang gasket serta gland dengan kabel uji tak bertegangan atau sumbat yang sesuai.</li>
<li>Tutup panel pada bodi 08 memakai enam pengikat M3.</li>
<li>Kencangkan satu tutup servis dengan empat pengikat M3.</li>
<li>Arahkan sedikit air uji dari botol manual ke permukaan kaca di atas baki.</li>
<li>Lap bagian luar hingga kering.</li>
<li>Buka penutup dengan sisi basah menjauhi bagian dalam.</li>
<li>Periksa tisu di sekitar setiap sambungan.</li></ol>
<div><p><strong>Jeda · Seluruh tisu tetap kering?</strong></p><p>Lanjut setelah semua bagian benar-benar kering. Uji ini hanya menyaring kebocoran yang terlihat saat percobaan.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Tandai lokasi basah pertama. Perbaiki satu sambungan. Ulangi dengan tisu baru. Jangan memasukkan elektronik saat masih ada air atau embun.</p></details></div>
<h3>6F. Pasang C110 dan periksa gambar</h3>
<ol><li>Kembalikan mekanisme yang dilepas saat uji rembes dengan daya terputus.</li>
<li>Ikat kaki C110 ke slot dalam tray 12 menggunakan dua tali.</li>
<li>Pasang empat M3 beserta ring lewat slot luar ke dudukan atas.</li>
<li>Lewatkan kabel kamera melalui gland yang sesuai.</li>
<li>Hubungkan catu asli kamera di area kering.</li>
<li>Buka gambar langsung melalui <a href="wiring.md#status-r2">VLC</a>.</li>
<li>Geser tray sampai tepi housing dan wiper yang parkir tidak menutupi area amatan.</li>
<li>Periksa pantulan kaca pada kondisi cahaya terang dan gelap.</li>
<li>Putuskan daya kamera.</li>
<li>Kencangkan pengikat tray tanpa menjepit kabel.</li>
<li>Tutup kembali housing dengan gasket yang duduk rata.</li>
<li>Ulangi pemeriksaan gambar setelah housing tertutup.</li></ol>
<div><p><strong>Sebelum pemasangan di lapangan</strong></p><p>Batasi ujung ulir adaptor yang masuk ke housing hingga 6 mm sesuai rancangan. Periksa kembali kedalaman aktual. Minta penanggung jawab mesin menyetujui titik pemasangan, retensi mekanis, ruang gerak pintu, suhu, getaran, ketahanan terhadap coolant dan serpihan. Pemasangan hanya saat energi mesin sudah diisolasi sesuai prosedur lokasi. Gunakan dudukan yang telah dinilai layak menahan beban.</p></div>
<h3>Kriteria rakitan dianggap siap diuji</h3>
<ul>
<li>Kamera terpasang kokoh, fokus/frame sesuai, dan kaca tidak bergoyang.</li>
<li>Wiper melewati seluruh sapuan tanpa menyentuh housing, klip, kamera, atau bagian mesin.</li>
<li>Wiper kembali ke posisi parkir dan microswitch terbaca konsisten.</li>
<li>Nozzle menyemprot ke bidang kaca; pompa dan selang tidak bocor.</li>
<li>Kabel dan selang tidak tertarik atau terjepit di seluruh gerak pintu/cover yang diperiksa.</li>
<li>Bracket tidak bergeser, dan housing dapat dibuka untuk servis tanpa membongkar seluruh instalasi.</li>
</ul>
<p>Catat revisi STL, material, orientasi cetak, hasil kupon, dimensi hardware, serta perubahan posisi bracket. Dengan begitu, rakitan berikutnya bisa diulang tanpa menebak ulang setelan.</p>
<div><p><strong>Jeda · Mekanisme bebas dan sisi dalam tetap kering?</strong></p><p>Catat hasil uji pas dan rembes. Lanjut ke pemrograman dengan pompa dan motor tetap terlepas.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Kembali ke tahap pertama yang gagal. Periksa tiap komponen tanpa daya sebelum mengulang uji.</p></details></div>
</details>
<a href="https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/#fl-pintas">↑ Kembali ke pintasan</a>
</div>

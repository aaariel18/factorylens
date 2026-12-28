# OP1 2.2 · rekaman dan kalibrasi PanelUSB 2.1.1

[← Daftar dokumen](README.md) · [Sumber Edelweis](https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/)

> Arsip teknis 26 Desember 2026. Prototipe belum lulus uji fisik. Gunakan PanelUSB 2.1.1 untuk operasi. Sketch diagnosis hanya untuk pelacakan masalah.

<p><strong>PanelUSB 2.1.1 · ESP32 WROOM 38 pin.</strong> Pilih ESP32 Dev Module (core 2.0.17). Lepas daya motor dan pompa. Gunakan USB data ESP32 saja. Periksa jumper X1 dan ukur V–G 3,3 V sebelum menyambung modul. Unggah hanya <code>Latihan/PanelUSB/PanelUSB.ino</code>.</p><ul><li>S21 SDA dan S22 SCL untuk OLED dan MCP23017. S33 ke NO sakelar parkir, COM ke GND, pull-up 10 kΩ ke 3V3. Saat ditekan harus terbaca PARKIR.</li><li>S25 ke AIN1, S26 ke AIN2 (tetap LOW saat gerak satu arah), masing-masing dengan pull-down 10 kΩ. S27 ke gate Q1 lewat 330 Ω, 10 kΩ dari gate ke source. Verifikasi driver pompa pada 3,3 V sebelum memasang beban.</li><li>MCP23017 memakai GPA0–3 untuk baris, GPA4–6 untuk kolom. GPB1 merah, GPB0 kuning, GPA7 hijau. Pakai 1 kΩ per warna dan GND bersama.</li></ul><p>Firmware memeriksa konflik GPIO saat kompilasi. Kompilasi dan simulasi logika lulus. Kontinuitas X1, arus beban dan fungsi pada mesin belum diuji.</p>

<h3 id="rekam22">Perekam 2.2 · kapan video berhenti?</h3>
<p>Gunakan <strong>rekam.py dari paket 2.2</strong>. Jika ESP32 sudah memakai PanelUSB 2.1.1, cukup ganti folder latihan di laptop dan simpan rekaman lama terpisah. Tidak perlu flash ulang. Satu kamera, profil 07, AVI MJPEG 10 fps tetap tanpa suara. Durasi putar bisa berbeda dari waktu nyata bila frame terlambat.</p>
<ul><li><strong>Normal.</strong> Ketika SIAP, tekan 0 → 7 → *. Tunggu REKAM. Tekan # untuk selesai. Batas rekaman 60 detik sudah dihapus. Batas 60 detik di menu kalibrasi hanya membatalkan edit yang tidak aktif.</li><li><strong>Opsional.</strong> Tambahkan <code>--durasi 2700</code> di akhir perintah --port untuk batas 45 menit. # tetap bisa mengakhiri lebih awal. Durasi 0 berarti tanpa batas waktu sesi. Uji --uji tetap tiga detik.</li><li><strong>Setiap 10 menit</strong> video berganti file tanpa perlu menekan tombol. Ubah dengan <code>--segmen 15</code> (1–15 menit). Urutkan file satu sesi berdasarkan p0001, p0002 dan seterusnya. Cek satu baris CSV per AVI. OK berarti jumlah frame bisa dibaca ulang, bukan bukti tidak ada kejadian terlewat.</li><li><strong>Sesi berikut.</strong> Tunggu SIMPAN → SELESAI → SIAP lalu tekan 07* kembali. Keluar dengan Ctrl+C saat SIAP. Jangan mengunci laporan.csv di Excel selama aplikasi aktif.</li></ul>
<details><summary>Ruang disk, koneksi putus dan pemeriksaan hasil</summary><p>Ukur ukuran rekaman satu menit pada kondisi gerak sebenarnya. Kalikan dengan lama kerja dan sisakan cadangan. Syarat minimum 512 MiB saat mulai tidak menjamin cukup satu sesi. Di bawah 128 MiB perekam menghentikan penulisan. Jangan biarkan laptop tidur.</p><p>Jika pembacaan kamera gagal, aplikasi menutup bagian aktif sebagai PERIKSA bila disk dapat ditulis dan mencoba koneksi kembali hingga tiga kali. Setelah SIAP, cek posisi parkir dan mulai sesi baru secara manual. Tidak ada video selama koneksi putus. Jika aplikasi keluar, perbaiki penyebab lalu jalankan lagi. Putus listrik dapat merusak AVI aktif atau membuat catatan CSV hilang.</p><p>Uji meja tanpa daya aktuator. Rekam 75 detik memakai <code>--segmen 1</code>. Tunjukkan jam di awal dan akhir. Harapkan dua AVI satu sesi, dua baris OK dan sesi kedua bisa dimulai. Putar keduanya sebelum menerima hasil. Uji kehilangan RTSP secara terpisah. Jangan gunakan rekaman untuk mengukur waktu siklus presisi.</p></details>

<p><strong>Mulai dari satu jaringan.</strong> Sambungkan laptop dan C110 ke router yang sama dengan DHCP aktif, tanpa isolasi klien. Gunakan Wi-Fi 2,4 GHz untuk kamera. Cari IP aktual di Tapo. Jika VLC bisa menampilkan video, lewati konfigurasi dua LAN. Server tambahan tidak diperlukan.</p>

<h3 id="lan-op1">Jaringan dua LAN · dari laptop sampai kamera</h3>
<p><strong>Contoh lab, belum diuji pada jaringan Anda.</strong> Gunakan Ubuntu Server 24.04 khusus lab dengan dua port Ethernet dan laptop Windows 11 atau Ubuntu. Laptop menjalankan rekam.py dan menerima USB ESP32. Server meneruskan video, bukan penyimpan rekaman. Jika kamera sudah bisa dibuka langsung, lanjutkan ke uji VLC tanpa mengganti jaringan.</p>
<p>Gunakan switch terpisah dari produksi. Sambungkan laptop dan LAN1 server ke switch, LAN2 ke satu port LAN TL-WR844N. Kamera memakai Wi-Fi 2,4 GHz. Matikan Wi-Fi dan VPN laptop selama uji agar hasil benar-benar melalui server. Semua alamat berikut memakai /24 (255.255.255.0). Pastikan tidak bentrok dengan jaringan lain.</p>
<ul><li>Laptop Ethernet <strong>192.168.10.20</strong>, tanpa gateway pada port lab.</li><li>LAN1 server <strong>192.168.10.1</strong> di enp1s0. LAN2 <strong>192.168.2.1</strong> di enp2s0. Keduanya tanpa default gateway di lab terisolasi.</li><li>TL-WR844N <strong>192.168.2.2</strong> untuk administrasi. Tapo C110 <strong>192.168.2.51</strong> dengan gateway <strong>192.168.2.1</strong>. Kamera mengirim balasan lewat LAN2 server.</li></ul>
<details><summary>1 · Siapkan server dan alamat kedua port</summary>
<p>Kerjakan dari konsol lokal. Saat internet masih tersedia, pasang paket di bawah. Catat konfigurasi awal dan cocokkan nama port dengan mencabut satu kabel bergantian. Ganti enp1s0 dan enp2s0 di semua contoh jika berbeda. Jangan menimpa konfigurasi kantor, cloud-init, Docker, UFW atau firewall yang sudah aktif. Contoh ini memerlukan server lab bersih dengan Netplan networkd, tanpa aturan lain atau DHCP lain pada LAN2.</p>
<pre style="overflow-x:auto;white-space:pre"><code>sudo apt update
sudo apt install nftables dnsmasq-base
ip -br link
ip -br addr
ip route
sudo netplan get
sudo nft list ruleset
sysctl net.ipv4.ip_forward
sudo cp -a /etc/netplan /root/netplan-sebelum-op1
sudo cp -a /etc/nftables.conf /root/nft-sebelum-op1.conf</code></pre>
<p>Lepaskan koneksi internet lab. Edit definisi yang ada dengan sudo nano pada berkas YAML aktif di /etc/netplan/. Jangan mendefinisikan port dua kali. Gunakan spasi dan pertahankan konfigurasi perangkat lain.</p>
<pre style="overflow-x:auto;white-space:pre"><code>network:
  version: 2
  renderer: networkd
  ethernets:
    enp1s0:
      dhcp4: false
      addresses: [192.168.10.1/24]
    enp2s0:
      dhcp4: false
      addresses: [192.168.2.1/24]</code></pre>
<p>Jalankan <code>sudo netplan generate</code> lalu <code>sudo netplan try</code>. Konfirmasi hanya jika benar. Periksa <code>ip -br addr</code> dan <code>ip route</code>. Kedua subnet harus muncul sebagai jaringan langsung. Server tidak memerlukan static route tambahan.</p></details>
<details><summary>2 · Siapkan TL-WR844N dan Tapo C110</summary>
<p>Jika kamera baru, lakukan pairing dan buat Camera Account lebih dahulu di Wi-Fi 2,4 GHz berinternet yang Anda kelola. Catat MAC Wi-Fi kamera. Siapkan AP lab dengan SSID, keamanan dan kata sandi yang sama, lalu matikan hotspot awal. Jangan memakai SSID produksi. Jaringan lab ini tidak menyediakan internet atau akses cloud.</p>
<p>Contoh mengikuti gambar dengan AP manual LAN-ke-LAN. Pisahkan WR844N dari server, sambungkan laptop langsung dan gunakan DHCP sementara. Masuk ke tplinkwifi.net atau alamat gateway pada ipconfig. Cadangkan pengaturan. Di Network → LAN, set IP 192.168.2.2/24. Masuk kembali memakai IP baru dari laptop sementara 192.168.2.20/24. Nonaktifkan DHCP Server. Atur Wi-Fi utama WPA2-AES, matikan isolasi klien dan WPS, simpan lalu reboot. Kosongkan WAN. Jika memilih mode Access Point bawaan, ikuti port uplink sesuai manual revisi perangkat dan pastikan DHCP AP mati. Jangan pasang dua uplink.</p>
<p>Pasang LAN2 ke AP. Kembalikan laptop ke switch. Di server jalankan DHCP khusus LAN2 berikut. Ganti AA:BB:CC:DD:EE:FF dengan MAC C110 asli. Alamat .51 sengaja di luar pool dinamis. Jangan menjalankan dua DHCP pada segmen yang sama.</p>
<pre style="overflow-x:auto;white-space:pre"><code>sudo nano /etc/factorylens-dhcp.conf</code></pre>
<pre style="overflow-x:auto;white-space:pre"><code>port=0
interface=enp2s0
bind-dynamic
dhcp-range=192.168.2.100,192.168.2.120,255.255.255.0,12h
dhcp-host=AA:BB:CC:DD:EE:FF,192.168.2.51
dhcp-option=3,192.168.2.1
dhcp-option=6
log-dhcp</code></pre>
<p>Buat <code>/etc/systemd/system/factorylens-dhcp.service</code> dengan sudo nano.</p>
<pre style="overflow-x:auto;white-space:pre"><code>[Unit]
Description=DHCP kamera FactoryLens
After=network-online.target
Wants=network-online.target
[Service]
ExecStart=/usr/sbin/dnsmasq --keep-in-foreground --conf-file=/etc/factorylens-dhcp.conf
Restart=on-failure
[Install]
WantedBy=multi-user.target</code></pre>
<pre style="overflow-x:auto;white-space:pre"><code>sudo dnsmasq --test --conf-file=/etc/factorylens-dhcp.conf
sudo systemctl daemon-reload
sudo systemctl enable --now factorylens-dhcp
sudo journalctl -u factorylens-dhcp -n 30</code></pre>
<p>Nyalakan ulang kamera dengan DHCP aktif. Cari DHCPACK untuk .51 dan MAC yang benar. Jika belum ada, cek SSID, MAC, kabel LAN2 dan layanan DHCP. Uji dari server dengan <code>timeout 5 bash -c 'echo &gt; /dev/tcp/192.168.2.51/554' &amp;&amp; echo OK</code>. Selesaikan masalah di sisi kamera dahulu jika gagal.</p></details>
<details><summary>3 · Aktifkan routing terbatas di Ubuntu Server</summary>
<p>Contoh ini hanya untuk server lab dengan forwarding awal 0 dan ruleset kosong. Tambahkan blok berikut di akhir /etc/nftables.conf melalui sudo nano. Aturan ini menolak penerusan lain, termasuk IPv6. Kebijakan ini tidak mengatur akses ke layanan milik server sendiri. Jangan gunakan di router bersama.</p>
<pre style="overflow-x:auto;white-space:pre"><code>table inet factorylens {
  chain forward {
    type filter hook forward priority 0; policy drop;
    iifname "enp1s0" oifname "enp2s0" ip saddr 192.168.10.20 ip daddr 192.168.2.51 tcp dport 554 ct state new,established counter accept
    iifname "enp2s0" oifname "enp1s0" ip saddr 192.168.2.51 ip daddr 192.168.10.20 tcp sport 554 ct state established counter accept
  }
}</code></pre>
<p>Jalankan satu per satu. Jika ada galat, berhenti. Pastikan kedua aturan terlihat sebelum mengaktifkan forwarding. Tidak diperlukan NAT atau port forwarding internet.</p>
<pre style="overflow-x:auto;white-space:pre"><code>sudo nft -c -f /etc/nftables.conf
sudo systemctl enable nftables
sudo systemctl restart nftables
sudo nft list chain inet factorylens forward
sudo sysctl -w net.ipv4.ip_forward=1</code></pre>
<p>Pengaktifan ini sementara. Setelah uji rekaman lulus, agar forwarding baru aktif sesudah firewall saat boot, buat <code>/etc/systemd/system/factorylens-route.service</code> dengan isi berikut.</p>
<pre style="overflow-x:auto;white-space:pre"><code>[Unit]
Description=Routing lokal FactoryLens
Requires=nftables.service
After=nftables.service
[Service]
Type=oneshot
RemainAfterExit=yes
ExecStartPre=/usr/sbin/nft list chain inet factorylens forward
ExecStart=/usr/sbin/sysctl -w net.ipv4.ip_forward=1
ExecStop=/usr/sbin/sysctl -w net.ipv4.ip_forward=0
[Install]
WantedBy=multi-user.target</code></pre>
<p>Jalankan <code>sudo systemctl daemon-reload</code> lalu <code>sudo systemctl enable --now factorylens-route</code>. Setelah reboot cek ulang sysctl, aturan nft dan DHCP. Jangan mematikan firewall ketika forwarding masih aktif.</p></details>
<details><summary>4 · Atur laptop dan uji rute ke satu kamera</summary>
<p><strong>Windows 11.</strong> Buka ncpa.cpl → Ethernet → Properties → IPv4. Isi 192.168.10.20 dan mask 255.255.255.0. Gateway dan DNS port lab kosong. Di PowerShell Administrator cek indeks Ethernet. Ganti 12 dengan ifIndex yang benar. Jika sudah ada rute .51, periksa dahulu dan jangan menimpanya.</p>
<pre style="overflow-x:auto;white-space:pre"><code>Get-NetAdapter
ping 192.168.10.1
route -p add 192.168.2.51 mask 255.255.255.255 192.168.10.1 if 12
route print 192.168.2.51
Test-NetConnection 192.168.2.51 -Port 554</code></pre>
<p>Target <code>TcpTestSucceeded : True</code> dengan SourceAddress 192.168.10.20. Ping ke kamera boleh gagal karena filter hanya mengizinkan RTSP TCP.</p>
<p><strong>Ubuntu Desktop.</strong> Settings → Network → Wired → IPv4 → Manual. Isi 192.168.10.20/24 tanpa gateway. Pada Routes tambahkan 192.168.2.51, mask 255.255.255.255, gateway 192.168.10.1. Terapkan dan sambungkan ulang.</p>
<pre style="overflow-x:auto;white-space:pre"><code>ip route get 192.168.2.51
timeout 5 bash -c 'echo &gt; /dev/tcp/192.168.2.51/554' &amp;&amp; echo OK</code></pre>
<p>Harus lewat 192.168.10.1 dengan sumber .20. Jika port hanya bisa dibuka dari server, periksa gateway kamera, rute laptop, forwarding dan penghitung paket <code>sudo nft list chain inet factorylens forward</code>. Jangan membuka semua port.</p></details>
<details><summary>5 · Pastikan video dan berkas rekaman dapat dibaca</summary>
<p>Pilih RTP melalui RTSP (TCP) pada pengaturan Input/Codecs VLC atau jalankan <code>vlc --rtsp-tcp rtsp://192.168.2.51:554/stream2</code> bila VLC tersedia di PATH. Gunakan Camera Account lokal. Jika port terbuka tetapi layar gelap, cek mode privasi, kredensial dan transport TCP. Tutup VLC sebelum menjalankan rekam.py. Ikuti langkah di bawah sampai SELESAI, lalu putar AVI dan cocokkan CSV. Ulangi sesudah reboot. Catat hasil aktual. Mode --uji tidak membuktikan kamera dapat diakses.</p>
<p><strong>Pemulihan lab.</strong> Hapus rute Windows dengan <code>route delete 192.168.2.51 mask 255.255.255.255 192.168.10.1</code> atau hapus rute di profil Ubuntu. Pulihkan IPv4 laptop. Di server hentikan dan nonaktifkan factorylens-route serta factorylens-dhcp dengan systemctl disable --now. Jalankan <code>sudo sysctl -w net.ipv4.ip_forward=0</code> dan verifikasi sebelum mengembalikan nftables.conf serta berkas Netplan dari cadangan. Restart nftables, jalankan netplan try, lalu pulihkan AP secara terpisah.</p></details>
<p>Acuan konfigurasi · <a href="https://www.tp-link.com/id/home-networking/wifi-router/tl-wr844n/v1/">TL-WR844N</a> · <a href="https://www.tp-link.com/us/support/faq/2680/">RTSP Tapo</a> · <a href="https://documentation.ubuntu.com/security/security-features/network/firewall/nftables/">Firewall Ubuntu</a> · <a href="https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008/">Rute Windows</a>.</p>

<div>
<a name="rekam-laptop"></a><h2>Rekam satu sesi dan periksa hasilnya</h2><p><b>Tanpa perangkat</b> — gunakan Python 3.12 dan mode <code>--uji</code>. Ini hanya memeriksa alur penyimpanan.</p><p><b>Dengan perangkat</b> — nyalakan C110 memakai adaptor bawaannya. Pastikan gambar tampil di VLC, lalu tutup VLC. Uji T/X hanya berlaku pada sketch diagnosis. Cabut daya dan pasang <a href="wiring.md#ryg-38">LED RYG</a> dengan satu resistor 1 kΩ per warna. Biarkan motor dan pompa terlepas. Sambungkan kembali hanya USB data ESP32. Gunakan PanelUSB dan rekam.py dari ZIP OP1 2.2 yang sama. Setelah latihan A–D lulus, unggah <code>PanelUSB.ino</code> untuk menggantikan sketch diagnosis. Tutup Serial Monitor agar <code>rekam.py</code> bisa memakai port USB.</p><p><a href="https://github.com/aaariel18/factorylens/raw/main/docs/cnc-v2/FactoryLens-OP1-2.2.zip">Unduh FactoryLens-OP1-2.2.zip</a></p><p><b>Sebelum ekstraksi</b> · Unduh ZIP versi yang tercantum di sini. Bandingkan SHA-256 dengan nilai berikut. Jika berbeda, jangan jalankan program. <a href="unduhan.md#cek-arsip">Cara cek</a></p><pre><code>b2571e2c52787d77bfb6c2213695c04b8bdf915922321dc026eb2ac37d4a24be</code></pre>
<a name="panelusb-2"></a><h3>PanelUSB 2.1.1 · satu kali upload untuk rekaman, wiper dan pompa</h3>
<p><a href="https://github.com/aaariel18/factorylens/raw/main/docs/cnc-v2/FactoryLens-OP1-2.2.zip">Unduh FactoryLens-OP1-2.2.zip</a> · <a href="unduhan.md#fl-latihan">Cek SHA-256 sebelum ekstraksi</a></p><p>Buka <code>Latihan/PanelUSB/PanelUSB.ino</code> dan unggah ke ESP32 klasik 38 pin. Empat sketch lama di ZIP hanya untuk diagnosis terpisah. Untuk berpindah dari servis ke rekaman, cukup ganti program di laptop. Jangan unggah sketch lain. Gunakan <a href="wiring.md#pin-berwarna">peta kabel</a> dan <a href="daya-gpio.md#gpio-r2">tabel pin</a>.</p>
<aside><b>Uji meja dahulu.</b> Cabut daya B2 dan B3 serta beban. Gunakan USB ESP32 saja. S1 harus bisa memutus motor dan pompa secara fisik. Tombol keypad dan software tidak menggantikan pemutus ini. Jangan uji pada CNC aktif. Belum ada validasi fisik untuk waktu sapuan, debit, arus macet atau IRLZ34N pada Gate 3,3 V.</aside>
<h4>1. Tes tanpa kamera</h4><p>Ikuti instalasi Python di <a href="rekaman.md#rekam-usb">latihan laptop</a>. Tutup Serial Monitor dan rekam.py. Dari folder Latihan, pilih perintah sesuai sistem operasi dan ganti port dengan port ESP32.</p>
<p>Windows PowerShell</p><pre><code>.\.venv\Scripts\python.exe servis.py --port COM5</code></pre><p>Linux</p><pre><code>.venv/bin/python servis.py --port /dev/ttyUSB0</code></pre>
<p>Tunggu <b>SERVIS</b> di OLED. SW1 memakai COM ke GND dan NO ke S33 dengan pull-up 10 kΩ ke 3,3 V. Tekan untuk melihat PARKIR, lepas untuk melihat LEPAS. Jika terbalik atau tidak berubah, matikan daya dan cek kontak. Kabel putus bisa terbaca LEPAS dan korslet ke GND bisa terbaca PARKIR.</p>
<a name="kalibrasi-21"></a><h4>Kalibrasi lewat keypad dan OLED</h4><p><b>Upload PanelUSB 2.1.1 satu kali.</b> Selanjutnya ubah waktu lewat menu. Microswitch SW1 tetap menentukan titik parkir. Menu mengatur batas waktu gerak, bukan sudut sapuan atau kecepatan motor.</p>
<ol><li>Matikan S1 dan lepaskan suplai B2 serta B3. Pertahankan USB data ESP32 dan jalankan <code>servis.py</code> seperti di atas. Jangan buka <code>rekam.py</code> bersamaan.</li><li>Tunggu <b>SERVIS</b> tanpa gerakan, FAULT atau pilihan 9 yang masih aktif. Tekan <b>8</b> untuk membuka KALIBRASI. Output gerak dinonaktifkan saat menu terbuka.</li><li>Gunakan <b>2 / 8</b> untuk memilih baris sebelumnya atau berikutnya. Tekan <b>4 / 6</b> untuk mengurangi atau menambah nilai. Tekan dan lepaskan tiap tombol.</li><li>Tekan <b>*</b> untuk memeriksa empat nilai. Saat muncul SIMPAN KE ESP32?, tekan <b>*</b> lagi. Tunggu <b>TERSIMPAN</b> dan tekan <b>#</b> untuk keluar. Sebelum konfirmasi terakhir, # membatalkan draf. Tombol <b>0</b> memuat nilai awal sebagai draf yang masih perlu dikonfirmasi.</li></ol>
<div aria-label="Kalibrasi dalam milidetik"><table><thead><tr><th>Menu</th><th>Awal</th><th>Rentang</th><th>Langkah</th><th>Fungsi</th></tr>
</thead><tbody><tr><td>Semprot</td><td>250 ms</td><td>50–500 ms</td><td>25 ms</td><td>Lama pompa aktif</td></tr>
<tr><td>Lepas</td><td>600 ms</td><td>100–1.000 ms</td><td>50 ms</td><td>Batas waktu SW1 lepas sejak motor mulai</td></tr>
<tr><td>Siklus</td><td>2.500 ms</td><td>500–4.000 ms</td><td>100 ms</td><td>Batas kembali ke SW1 sejak motor mulai</td></tr>
<tr><td>Stabil</td><td>200 ms</td><td>100–500 ms</td><td>25 ms</td><td>Jeda sebelum memeriksa parkir setelah motor mati</td></tr>
</tbody></table></div>
<p><b>Contoh dari pengaturan awal.</b> Tekan <code>8 → 6 → * → * → #</code> untuk mengubah Semprot dari 250 ke 275 ms. Dengan beban tetap terputus, reset ESP32, sambungkan kembali servis.py dan buka menu 8. Pastikan Semprot terbaca 275 ms. Untuk kembali ke nilai awal dari dalam menu, tekan <code>0 → * → * → #</code>.</p>
<p><b>Jika tidak bisa menyimpan</b>, pastikan Siklus setidaknya 200 ms lebih lama dari Lepas. Draf ditutup setelah 60 detik tanpa input atau saat servis terputus. Empat nilai disimpan bersama di <a href="https://docs.espressif.com/projects/arduino-esp32/en/latest/api/preferences.html">NVS ESP32 melalui Preferences</a> dan dibaca ulang untuk diperiksa. Penghapusan flash bisa menghilangkan data. Jika muncul NVS GAGAL atau NVS ERROR, gerakan diblokir. Biarkan S1 mati, periksa catu dan partisi, lalu coba simpan nilai awal dan cek lagi setelah reset.</p>
<aside>Rentang menu adalah batas perangkat lunak. Ukur waktu dan arus unit nyata di meja, ubah satu nilai per uji dan jangan memperpanjang timeout untuk mengatasi mekanisme macet. Uji fisik penyimpanan setelah listrik dicabut belum dilakukan.</aside><h4>2. Pilih perintah saat PARKIR</h4><p>Perintah hanya diterima dalam <b>SERVIS</b> atau <b>REKAM</b> dengan komunikasi aktif. Tekan <b>9</b>, lepaskan, lalu pilih satu angka dalam tiga detik. Jangan tekan bersamaan. Mulai rekaman tidak memicu gerakan otomatis.</p>
<ul><li><b>9 lalu 1</b> · Wiper satu siklus. S25 HIGH, S26 LOW. Engkol bergerak searah. SW1 harus lepas stabil lalu tertekan kembali. Kedua input kembali LOW saat kontak kembali. Motor dapat meluncur setelah daya penggerak berhenti.</li><li><b>9 lalu 2</b> · Pompa saja. S27 HIGH mengikuti Semprot (awal 250 ms). SW1 harus tetap di posisi PARKIR.</li><li><b>9 lalu 3</b> · Semprot, matikan pompa, kemudian satu siklus wiper. Tidak ada sensor aliran. Periksa sendiri bahwa kaca basah sebelum uji sapuan.</li><li><b>#</b> · Batalkan pilihan. Saat siklus berjalan, perintah ini mematikan output dan mengunci FAULT. <b>Saat REKAM, # juga mengakhiri video.</b></li></ul>
<h4>3. Periksa sinyal tanpa beban dengan nilai awal</h4><ol><li>Gunakan logic analyzer kompatibel 3,3 V di S25, S26 dan S27 terhadap GND. Pastikan ketiganya LOW saat boot. Tahan SW1 sampai PARKIR. Uji 9 lalu 2. Hanya S27 boleh aktif.</li><li>Uji 9 lalu 1. Saat motor diperintahkan bergerak, lepas SW1 sebelum 600 ms dengan waktu stabil 20 ms. Tekan lagi sebelum 2.500 ms sejak motor mulai. Pertahankan parkir selama pemeriksaan 200 ms. Untuk 9 lalu 3, tunggu semprotan selesai sebelum melepas SW1.</li><li>Ulangi dengan SW1 terus ditekan, lalu pada uji berbeda tanpa kembali ke parkir. Harapkan output LOW dan FAULT merah. Putus daya beban, periksa penyebab, kembalikan mekanisme ke parkir dengan aman tanpa daya, lalu reset ESP32. Tidak ada pencarian parkir otomatis. Jangan menyambung ulang S1 saat perintah masih aktif.</li></ol>
<p>Gunakan <a href="rekaman.md#kalibrasi-21">menu 8</a> untuk menyetel waktu. Ukur gerakan tanpa linkage dengan catu berbatas arus dan periksa lintasan manual sebelum merakit. Perubahan waktu tidak memerlukan upload ulang. Periksa kelayakan driver pompa, isi jalur air dan gunakan baki terpisah sebelum uji basah.</p>
<p>Task penggerak memerintahkan OFF dan mengunci gangguan saat siklus aktif jika pesan laptop tidak diperbarui selama 1,5 detik, loop panel tertahan sekitar 400 ms atau status keluar dari mode yang diizinkan. Ini bergantung pada task yang masih berjalan. Indikator PUTUS memiliki batas terpisah 4,5 detik. FAULT mengalahkan warna rekaman, jadi lihat juga OLED dan log laptop.</p><p>Setelah semua output mati, putus daya beban dan tekan <b>Ctrl+C</b> di laptop. Tutup servis.py sebelum menjalankan rekam.py. Untuk uji pertama dengan kamera, biarkan beban tetap terlepas.</p><a name="ryg-status"></a><h3>Lampu otomatis saat merekam</h3><p>Panel membaca status dari laptop lewat USB 115200 baud. Tekan <b>0 → 7 → *</b>. Tunggu hijau sebelum memperlihatkan penanda pertama. Tekan <b>#</b> untuk mengakhiri sesi.</p><ul><li><b>Kuning · SERVIS, TUNGGU USB, SIAP, KODE, MULAI, SIMPAN.</b> Lihat OLED untuk membedakan tahap persiapan dan penyimpanan.</li><li><b>Hijau · REKAM.</b> Laptop sudah mengirim frame ke penulis video dan ukuran AVI bertambah dari ukuran awal. Penyangga video bisa menunda lampu hijau. Periksa hasil akhir setelah sesi.</li><li><b>Merah · FAULT, GAGAL atau PUTUS.</b> Selama panel mendapat daya, PUTUS muncul jika status aktif tidak diperbarui lebih dari 4,5 detik. Sebelum perekam berjalan ini wajar. Saat merekam, cek terminal, USB dan stream kamera. Bila USB dicabut, panel dapat mati total.</li><li><b>Padam · pastikan OLED menampilkan SELESAI.</b> Perekam sudah membaca ulang jumlah frame yang ditulis dan menyimpan laporan. Buka AVI dan cocokkan CSV. Lampu padam saja tidak membuktikan sesi berhasil.</li></ul><p>SELESAI dan GAGAL bertahan hingga ada status baru atau reset. Jika LED tertukar, matikan daya dan periksa R → GPB1 (9), Y → GPB0 (8), G → GPA7 (7) dan GND bersama. Angka dalam kurung adalah indeks MCP23017.</p>
<details><summary>Versi dan hasil uji perangkat lunak</summary><p>PanelUSB 2.1.1 berhasil dikompilasi ulang di Arduino CLI 1.6.1, ESP32 Dev Module (<code>esp32:esp32:esp32</code>), core 2.0.17. Pustaka Adafruit MCP23017 2.3.2, BusIO 1.17.4, GFX 2.0.1 dan SSD1306 2.5.18. PanelUSB memakai 312.285 byte program dan 22.048 byte variabel global. Pastikan modul 38 pin adalah ESP32 klasik WROOM yang cocok dengan target ini.</p><p>Uji sintetis Python 3.12.16 menghasilkan AVI 30 frame dan CSV UJI. Simulasi serial dan kamera mencakup START ganda, penyimpanan dan aliran terputus. Simulasi panel memeriksa perpindahan warna, batas waktu dan status akhir. Simulasi versi 2.1 dengan NVS tiruan memeriksa edit, batal, validasi batas, simpan, muat ulang, kesalahan tulis dan penerapan waktu pada output simulasi. Pada versi 2.0 simulasi C++ memeriksa logika gerak normal, kontak memantul, timeout, pembatalan dan hilangnya komunikasi. Program servis diuji melalui port serial virtual. Uji fisik ESP32, penggerak, LED, Tapo dan CNC masih diperlukan.</p></details><p><b>Target uji</b> — pilih profil 07, tekan * untuk mulai, tunggu beberapa detik lalu tekan # untuk selesai. Putar AVI dan cocokkan sesi dengan catatan CSV. Jika hanya CSV yang muncul, periksa aliran kamera sebelum mengulang.</p>
<a name="rekam-usb"></a><h3>8A. Coba rekam satu sesi di laptop</h3>
<p><strong>Mulai dengan laptop saja.</strong> Mode <code>--uji</code> membuat gambar simulasi. Anda bisa memeriksa bahwa video dan laporan tersimpan tanpa ESP32, Tapo atau server. Unduh <a href="unduhan.md#fl-latihan">program latihan</a> dan cocokkan SHA-256 terlebih dahulu.</p>
<a name="fl-rekam-laptop"></a><h3>Uji pertama tanpa kamera</h3>
<ol><li>Pasang Python 3.12 64-bit pada laptop.</li>
<li>Bandingkan <a href="unduhan.md#cek-arsip">SHA-256 arsip latihan</a> dengan yang tercantum pada kartu unduhan.</li>
<li>Ekstrak arsip ke folder lokal yang dapat ditulisi.</li>
<li>Buka folder <code>Latihan</code> yang memuat <code>rekam.py</code> dan <code>requirements.txt</code>.</li>
<li>Buka terminal dari folder tersebut. Di Windows, klik kanan tempat kosong di folder lalu pilih <strong>Open in Terminal</strong>.</li>
<li>Jalankan tiga perintah sesuai sistem operasi, satu baris setiap kali. Tunggu setiap perintah selesai.</li></ol>
<p><strong>Windows · PowerShell</strong></p>
<pre><code>py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe rekam.py --uji</code></pre>
<p><strong>Ubuntu dengan Python 3.12 dan modul venv</strong></p>
<pre><code>python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python rekam.py --uji</code></pre>
<p>Contoh keluaran saat uji berhasil. Nama berkas mengikuti waktu laptop.</p>
<pre><code>SIAP
KODE 0
KODE 07
MULAI
REKAM
SIMPAN
SELESAI
hasil-uji/CNC07_07_...avi | 30 frame | hasil-uji/laporan.csv</code></pre>
<div><p><strong>Jeda · Video tiga detik dapat diputar?</strong></p><p>Buka AVI di VLC. Angka pada gambar harus berubah. Buka laporan.csv dan cari baris terbaru dengan 30 frame dan status UJI. Ini membuktikan proses simpan dan baca ulang pada laptop.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Jika requirements.txt tidak ditemukan, terminal dibuka di folder yang salah. Jika venv belum ada di Ubuntu 24.04, instal paket python3.12-venv. Jika cv2 atau serial tidak ditemukan, gunakan Python di .venv untuk instalasi dan menjalankan skrip. Periksa ruang kosong dan izin tulis folder.</p></details></div>
<h3>Sambungkan panel ke kamera melalui laptop</h3><p>Untuk uji dengan perangkat, laptop menerima tombol dari ESP32 melalui USB. Tapo mengirim gambar melalui jaringan lokal. Program <code>rekam.py</code> menyimpan video AVI dan laporan CSV, lalu mengirim status ke OLED dan lampu RYG. Biarkan catu motor dan pompa terlepas.</p><div><p><strong>Hasil akhir latihan</strong></p><p>Tekan <strong>0 → 7 → * → #</strong> untuk satu sesi. Simpan dua kertas bertuliskan MULAI dan SELESAI di dekat kamera. Gunakan keduanya untuk membuktikan bahwa berkas yang diputar memang berasal dari sesi yang baru direkam.</p></div>
<ol><li>Pastikan <a href="diagnosis.md#langkah-b">uji alamat I²C</a> sudah lulus.</li>
<li>Pastikan <a href="diagnosis.md#langkah-d">dua belas tombol</a> terbaca satu per tekanan.</li>
<li>Buka <code>PanelUSB/PanelUSB.ino</code> di Arduino IDE.</li>
<li>Ganti <code>OLED_ADDR</code> jika hasil pindai layar adalah 0x3D.</li>
<li>Unggah program ke ESP32 uji.</li>
<li>Periksa tulisan TUNGGU USB atau PUTUS pada OLED. Keduanya wajar saat program laptop belum berjalan.</li>
<li>Tutup Serial Monitor agar port USB bebas.</li>
<li>Uji alamat <code>rtsp://192.168.2.51:554/stream2</code> di VLC memakai IP kamera Anda dan akun kamera lokal.</li>
<li>Tutup VLC setelah gambar terbukti bergerak.</li>
<li>Tutup laporan.csv jika sedang dibuka di aplikasi spreadsheet.</li>
<li>Cari port dengan perintah pertama di bawah.</li>
<li>Ganti port contoh pada baris kedua dengan port yang baru terdeteksi.</li>
<li>Jalankan perintah kedua.</li></ol>
<p><strong>Windows</strong></p>
<pre><code>.\.venv\Scripts\python.exe -m serial.tools.list_ports
.\.venv\Scripts\python.exe rekam.py --port COM5</code></pre>
<p><strong>Ubuntu</strong></p>
<pre><code>.venv/bin/python -m serial.tools.list_ports
.venv/bin/python rekam.py --port /dev/ttyUSB0</code></pre>
<p>Gunakan terminal interaktif di jaringan privat. Isi kata sandi hanya pada prompt tersembunyi. Aplikasi membutuhkan sekurangnya 512 MiB ruang kosong untuk mulai dan dapat berhenti bila sisa ruang mendekati 128 MiB. Besarnya file tergantung gambar yang diterima.</p>
<ol><li>Ketik alamat IPv4 lokal kamera tanpa port.</li>
<li>Masukkan nama akun kamera lokal.</li>
<li>Masukkan kata sandi kamera saat diminta. Karakter tidak ditampilkan.</li>
<li>Tunggu OLED dan terminal menampilkan <strong>SIAP</strong>.</li>
<li>Tekan <strong>0</strong> hingga terlihat KODE 0.</li>
<li>Tekan <strong>7</strong> hingga terlihat KODE 07. Jika salah, tekan # sebelum memulai untuk membersihkan pilihan.</li>
<li>Tekan <strong>*</strong> satu kali.</li>
<li>Tunggu status <strong>REKAM</strong>.</li>
<li>Perlihatkan kertas MULAI selama lima detik.</li>
<li>Ganti dengan kertas SELESAI selama lima detik.</li>
<li>Tekan <strong>#</strong> satu kali.</li>
<li>Tunggu <strong>SIMPAN</strong> berubah menjadi <strong>SELESAI</strong>.</li>
<li>Putar AVI terbaru dari folder <code>rekaman</code> di VLC.</li>
<li>Cocokkan nama file dengan baris terakhir pada <code>rekaman/laporan.csv</code>.</li></ol>
<div><p><strong>Jeda · Kedua penanda terlihat berurutan dan CSV bertambah satu baris per segmen?</strong></p><p>Setelah SELESAI, tunggu SIAP lalu ketik 07* lagi. Jika program keluar, jalankan kembali --port.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Jika tampil ERR OLED, cocokkan IC dan alamat layar. Jika port sibuk, tutup Serial Monitor. Jika akses RTSP gagal, cek stream2 di VLC dengan akun lokal. Bila muncul PERIKSA, pisahkan file parsial, cek Wi-Fi kamera, kabel USB dan disk, lalu ulangi uji. Jangan menggunakan rekaman parsial untuk laporan produksi.</p></details></div>
<div><p><strong>Batas latihan USB</strong></p><p>Satu kamera, satu profil 07, sesi berulang sampai # atau batas --durasi. Perekam memakai MJPEG pada 10 fps tetap tanpa suara. Saat jaringan terlambat, durasi putar bisa berbeda dari waktu sebenarnya. Cek log laptop dan putar berkas. Lampu hijau menandakan status penulisan selama sesi. Pemeriksaan file lengkap dilakukan saat sesi ditutup. Uji perangkat lunak memakai gambar sintetis dan sambungan serial simulasi, termasuk kondisi gambar putus dan START ganda. Integrasi Tapo dan ESP32 fisik tetap perlu dibuktikan.</p></div>
<a name="server-produksi"></a><h3>8B. Melanjutkan ke server FactoryLens</h3>
<p>Gunakan bagian ini ketika aplikasi server, repositori, akun dan dokumentasi API milik instalasi Anda sudah tersedia. Paket latihan hanya menjalankan perekam USB lokal. Untuk pengembangan jaringan, cocokkan bagian berikut dengan API yang benar-benar terpasang.</p>
<ol>
<li>Pastikan API health dapat diakses dari segmen sel CNC, lalu buat entri mesin dan kamera.</li>
<li>Konfigurasikan RTSP/ONVIF kamera dengan kredensial lokal dan reservasi IP.</li>
<li>Tentukan resolusi, FPS, kualitas kompresi, lokasi simpan, kapasitas retensi, dan aturan pembersihan.</li>
<li>Tambahkan profil pekerjaan melalui admin: kode profil, nama, instruksi, versi, status aktif, dan tanggal perubahan.</li>
<li>Uji satu sesi pendek: mulai, pastikan file muncul, akhiri, putar ulang file, lalu cocokkan metadata dengan laporan.</li>
<li>Aktifkan log layanan, health check, rotasi log, backup konfigurasi, serta pemantauan disk.</li>
</ol>
<p><strong>Verifikasi API sebelum memasang tombol operator.</strong> Daftar endpoint di bagian firmware adalah contoh kontrak, bukan jaminan endpoint itu sudah ada. Buka dokumentasi/source backend untuk melihat route nyata, metode HTTP, nama field, autentikasi, respons error, dan aturan sesi aktif. Buat satu profil uji nonproduksi. Dari server/API, buktikan health check, daftar profil, START, status sesi, dan FINISH bekerja sebelum tombol ESP32 mengirim permintaan.</p>
<p>Jika server hanya menampilkan halaman tetapi belum ada API atau service video, hentikan integrasi firmware di tahap jaringan. Catat API yang belum tersedia sebagai pekerjaan backend; jangan membuat indikator hijau berdasarkan respons buatan atau sekadar koneksi Wi-Fi.</p>
<p>Gunakan nama file yang konsisten, misalnya <code>{operator}_{YYYY-MM-DD}_{HH-MM}_{nama-proses}_{no-urut}.mp4</code>. Validasi nama agar karakter khusus tidak merusak path. Simpan video di disk data, bukan direktori sementara container. Batasi retensi dan lakukan uji pemulihan backup. Jika stream terputus atau disk penuh, sesi harus ditandai gagal/parsial dan operator diberi peringatan.</p>
<div><p><strong>Jeda · Apakah integrasi jaringan sudah bisa dipakai?</strong></p><p>Lanjutkan ke uji server bila endpoint nyata sudah terverifikasi. Untuk latihan USB, gunakan CSV lokal sebagai hasil akhir.</p><details><summary>Belum berhasil? Buka langkah perbaikan</summary><p>Jangan memakai endpoint contoh seolah layanan itu sudah terpasang. Ulangi latihan lokal untuk memisahkan masalah panel dari masalah server.</p></details></div>
</details>
<a href="https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/#fl-pintas">↑ Kembali ke pintasan</a>
</div>

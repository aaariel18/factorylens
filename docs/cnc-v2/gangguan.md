# Penerimaan dan troubleshooting

[← Daftar dokumen](README.md) · [Sumber Edelweis](https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/)

> Arsip teknis 26 Desember 2026. Prototipe belum lulus uji fisik. Gunakan PanelUSB 2.1.1 untuk operasi. Sketch diagnosis hanya untuk pelacakan masalah.

<div>
<a name="catatan-uji"></a><h2>9. Catatan penerimaan dan penanganan gangguan</h2>
<div aria-label="Tabel teknis; geser mendatar jika diperlukan"><table><thead><tr><th scope="col">Identitas</th><th scope="col">Catatan</th></tr>
</thead><tbody><tr><td>Tanggal / pemeriksa</td><td>_______________________________________________</td></tr>
<tr><td>U1 / revisi expansion</td><td>_______________________________________________</td></tr>
<tr><td>Pompa / RYG / motor</td><td>_______________________________________________</td></tr>
<tr><td>Firmware / library / STL hash</td><td>_______________________________________________</td></tr>
<tr><td>Fuse F0 / F1 / F2</td><td>_______________________________________________</td></tr>
</tbody></table></div><div aria-label="Tabel teknis; geser mendatar jika diperlukan"><table><thead><tr><th scope="col">Titik ukur</th><th scope="col">Tanpa beban</th><th scope="col">Beban / start</th><th scope="col">Lulus</th></tr>
</thead><tbody><tr><td>PS1 12 V</td><td>________ V</td><td>________ V / A</td><td>☐</td></tr>
<tr><td>X1 V–G (3,3 V)</td><td>________ V</td><td>________ V / A</td><td>☐</td></tr>
<tr><td>U1 / 3V3</td><td>________ V</td><td>________ V / A</td><td>☐</td></tr>
<tr><td>B2 / 5M</td><td>________ V</td><td>________ V / A</td><td>☐</td></tr>
<tr><td>B3 / 5P</td><td>________ V</td><td>________ V / A</td><td>☐</td></tr>
<tr><td>Pompa P1</td><td>________ A</td><td>________ A / ms</td><td>☐</td></tr>
<tr><td>L1 / arus tiap warna (mA)</td><td>G____ Y____ R____</td><td>Puncak ______ mA</td><td>☐</td></tr>
<tr><td>Suhu U4 / B2 / B3 / Q1</td><td>________ °C</td><td>________ °C</td><td>☐</td></tr>
</tbody></table></div><h3>Checklist akhir satu unit</h3><p>☐ Tidak ada auto-start setelah power/reset/fault; S1 memutus kedua aktuator.</p><p>☐ Siklus wipe selalu kembali park tanpa membebani hard-stop.</p><p>☐ Uji cairan tanpa kamera lulus; kaca, gasket, poros dan gland tetap kering di sisi elektronik.</p><p>☐ START dan FINISH menghasilkan satu video valid dan satu laporan yang cocok.</p><p>☐ Clearance mesin, kabel, suhu, interferensi dan akses operator disetujui teknisi lokasi.</p><p><b>Keputusan:</b> ☐ TAHAN / perbaiki    ☐ LULUS UJI MEJA    ☐ LULUS UJI LOKASI<br/>Pemeriksa: ____________________   Penanggung jawab mesin: ____________________</p>
<div aria-label="Tabel teknis; geser mendatar jika diperlukan"><table><thead><tr><th scope="col">Gejala</th><th scope="col">Periksa dahulu</th><th scope="col">Tindakan</th></tr>
</thead><tbody><tr><td>ESP32 reset saat motor mulai</td><td>Drop USB/3V3 dan jalur return</td><td>Pisahkan return B2/B3 dari logika, periksa kapasitas sumber dan kabel; jangan sekadar membesarkan fuse.</td></tr>
<tr><td>I²C hilang/layar kosong</td><td>SDA/SCL, 3V3, alamat, reset U2, jenis OLED</td><td>Uji satu periferal, ukur pull-up, kecilkan kabel dan jauhkan dari power.</td></tr>
<tr><td>Motor macet/tidak park</td><td>Linkage manual, cam, switch, arus dan rail</td><td>Putus daya; perbaiki mekanik. Hentikan melalui timeout, bukan menambah waktu motor menyala.</td></tr>
<tr><td>Pompa tidak mengalir/bocor</td><td>Arah port, priming, diode, selang, sifon</td><td>Uji di baki tanpa elektronik; jangan dry-run jika tidak diizinkan produsen.</td></tr>
<tr><td>RYG redup, tertukar atau terus menyala</td><td>GND, resistor per warna, MCP=1</td><td>Kirim X, cabut USB dan telusuri pin R/Y/G ke GPB1/GPB0/GPA7. Jangan melepas resistor untuk menambah terang.</td></tr>
<tr><td>Lampu hijau tapi video hilang</td><td>Respons server, file valid, stream/disk</td><td>Hijau mengikuti konfirmasi rekaman server. Simpan log dan hentikan sesi yang gagal.</td></tr>
</tbody></table></div>
<a href="https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/#fl-pintas">↑ Kembali ke pintasan</a>
</div>

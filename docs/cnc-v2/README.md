# FactoryLens CNC · Panduan teknis V.2

**[Mulai tutorial V.2 di Edelweis](https://edelweis.my.id/2026/12/26/factorylens-cnc-v2-panduan-esp32-tapo-c110/)**

[Dokumentasi asal di Edelweis](https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/) · [Proyek FactoryLens](../../README.md)

Versi panduan **V.2** memakai **paket OP1 2.2** dengan firmware **PanelUSB 2.1.1**. Ini dokumentasi prototipe CNC, terpisah dari aplikasi utama di repo. Mulai dengan laptop dan USB. Jangan aktifkan aktuator sebelum pemeriksaan daya, mekanik dan pemutus fisik. Catat hasil aktual sebelum pemasangan mesin.

1. [Latihan A–D dan diagnosis](diagnosis.md)
2. [Audit modul dan peta kabel](wiring.md)
3. [BOM dan alternatif](bom.md)
4. [Distribusi daya dan GPIO](daya-gpio.md)
5. [Panel OP1 dan terminal](panel.md)
6. [Housing C110, wiper dan pompa](housing.md)
7. [Pengujian G01–G10](uji.md)
8. [Sketch diagnosis dan batas API](firmware.md)
9. [PanelUSB 2.1.1, kalibrasi dan rekaman](rekaman.md)
10. [Penerimaan dan troubleshooting](gangguan.md)
11. [STL, checksum dan video CAD](unduhan.md)
12. [Datasheet dan riwayat revisi](referensi.md)

[Unduh ZIP OP1 2.2](https://github.com/aaariel18/factorylens/raw/main/docs/cnc-v2/FactoryLens-OP1-2.2.zip) · [Sketch](PanelUSB/PanelUSB.ino) Cocokkan SHA-256 sebelum ekstraksi. Keterangan hasil uji dan harga mengikuti catatan sumber, belum diuji ulang untuk edisi ini.


## Paket OP1 2.2

[Rekam dari laptop](rekam.py) · [Uji otomatis](test_rekam.py) · [Hasil uji sintetis](UJI-2.2.txt) · [Anggaran](Anggaran.csv)

Firmware tetap 2.1.1. Rekam sampai # atau batas pilihan. Satu AVI tiap 10 menit secara default. Tunggu SIAP untuk sesi berikutnya. Putus RTSP memerlukan mulai ulang sesi secara manual setelah tersambung. Versi lama disimpan sebagai arsip.

SHA-256 ZIP 2.2 `b2571e2c52787d77bfb6c2213695c04b8bdf915922321dc026eb2ac37d4a24be`

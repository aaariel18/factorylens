# Sketch diagnosis dan batas API

[← Daftar dokumen](README.md) · [Sumber Edelweis](https://edelweis.my.id/2026/12/12/factorylens-pilot-cnc-panel-operator-rekaman-housing-c110/)

> Arsip teknis 26 Desember 2026. Prototipe belum lulus uji fisik. Gunakan PanelUSB 2.1.1 untuk operasi. Sketch diagnosis hanya untuk pelacakan masalah.

<div>
<a name="firmware-r2"></a><h2>8. Firmware, diagnosis dan integrasi rekaman</h2>
<p><b>Status:</b> sketch bagian kode diagnosis hanya diagnosis logika. Firmware produksi yang mengatur motor, pompa, parkir, Wi-Fi, keypad dan API server belum dibangun/divalidasi dalam dokumen ini. File program dan video lama bukan bukti kompatibilitas revisi wiring saat ini.</p><div aria-label="Tabel teknis; geser mendatar jika diperlukan"><table><thead><tr><th scope="col">Keadaan</th><th scope="col">Perilaku yang wajib diperiksa</th></tr>
</thead><tbody><tr><td>BOOT / FAULT</td><td>Output motor/pompa OFF terlebih dahulu. MCP output LOW sebelum mode OUTPUT. Kegagalan I²C/park/jaringan mencatat fault; aktuator tidak bergerak otomatis.</td></tr>
<tr><td>IDLE / pilih profil</td><td>Angka keypad memilih profil valid dari server; OLED menampilkan mesin, profil dan jaringan. Tolak multi-key. * meminta START; # meminta FINISH.</td></tr>
<tr><td>START_PENDING</td><td>Buat request dengan ID unik agar retry tidak membuat sesi ganda. Kuning sampai server memastikan sesi dan penulis video berjalan.</td></tr>
<tr><td>RECORDING</td><td>Hijau hanya bila rekaman terkonfirmasi. Kehilangan stream/disk/server menjadi status error yang terlihat, bukan hijau semu.</td></tr>
<tr><td>CLEANING</td><td>PanelUSB 2.1.1 · <a href="rekaman.md#panelusb-2">9 lalu 3</a> untuk semprot → satu siklus → parkir → OFF. Waktu semprot, batas gerak dan timeout ditetapkan hasil ukur. Lewati park awal sampai switch benar-benar lepas; kemudian cari tepi aktif berikutnya.</td></tr>
<tr><td>FINISH_PENDING</td><td>Kuning selama penutupan video; verifikasi file dapat diputar dan laporan mengarah file yang tepat. Setelah selesai kembali IDLE.</td></tr>
<tr><td>S1 / restart</td><td>Putus daya aktuator secara hardware. Firmware butuh reset fault dan perintah baru untuk bergerak setelah daya kembali; switch bukan deteksi keselamatan yang tersertifikasi.</td></tr>
</tbody></table></div><h3>API belum boleh ditebak</h3><p>Server rencana 192.168.2.40:8008 adalah alamat proyek dari kebutuhan pengguna, bukan endpoint terverifikasi. Tetapkan dahulu metode, path, autentikasi, JSON request/response, ID sesi, timeout, retry idempotent dan heartbeat. Jangan menyalin URL API rekaan ke firmware.</p><p>Uji RTSP kamera secara lokal di VLC; reservasi IP dan akun stream khusus. Untuk penerimaan rekaman: satu START → satu file → satu FINISH → satu baris laporan; putar file dari awal sampai akhir. Simulasikan stream putus, disk penuh dan server restart.</p>
<details id="kode-diagnosis"><summary>Buka kode diagnosis ESP32 dan salin seluruh program</summary><p>Di HP, baris panjang bisa terlihat terpisah. Salin seluruh blok agar angka, nama pin dan perintah tetap utuh.</p><p><b>Salin seluruh blok berikut ke satu sketch kosong bernama <code>FactoryLens_Diagnosis</code>.</b> Jika ada <code>setup()</code> atau <code>loop()</code> bawaan, hapus dahulu agar masing-masing hanya ada satu. Motor dan pompa harus dicabut. Setelah latihan keypad lulus, cabut USB, pasang LED sesuai <a href="wiring.md#ryg-38">peta RYG</a> dan sambungkan kembali USB. Tunggu MCP=1. Kirim <code>T</code> di Serial Monitor 115200. Harapkan TEST R, TEST Y, TEST G, lalu RYG OFF. Kirim <code>X</code> untuk menghentikan tes. Hijau selama tes hanya menandakan pemeriksaan LED.</p><p>Arduino IDE + board package Espressif; library Adafruit MCP23X17, Adafruit SSD1306, Adafruit GFX beserta dependensi. Versi library/core dipilih dan dicatat saat kompilasi. Logika urutan warna, pembatalan dan kondisi MCP tidak terdeteksi diuji dengan simulasi C++ memakai perangkat tiruan. Sketch diagnosis berhasil dikompilasi untuk ESP32 Dev Module dengan core 2.0.17. Uji fisik belum dilakukan.</p><p>Dua nilai <code>100000UL</code> menjaga kecepatan I²C pada 100 kHz selama dan setelah transfer OLED. Jika kompilasi gagal di baris ini, periksa versi dan <a href="https://github.com/adafruit/Adafruit_SSD1306/blob/master/Adafruit_SSD1306.h">parameter pustaka Adafruit SSD1306</a>. Perubahan ini belum diuji pada board.</p><pre><code>#include &lt;Arduino.h&gt;
#include &lt;initializer_list&gt;
#include &lt;Wire.h&gt;
#include &lt;Adafruit_MCP23X17.h&gt;
#include &lt;Adafruit_GFX.h&gt;
#include &lt;Adafruit_SSD1306.h&gt;
Adafruit_MCP23X17 mcp;
Adafruit_SSD1306 oled(128,64,&amp;Wire,-1,100000UL,100000UL);
const uint8_t OLED_ADDR=0x3C; // ubah sesuai scanner
const uint8_t rows[4]={0,1,2,3};
const uint8_t cols[3]={4,5,6};
const char keys[4][3]={{'1','2','3'},{'4','5','6'},
                         {'7','8','9'},{'*','0','#'}};
bool mOK=false,oOK=false;
char lastRaw=0,stable=0;
unsigned long changed=0,parkChanged=0;
bool parkRaw=HIGH,parkStable=HIGH;
// Nomor pin MCP, bukan GPIO ESP32
const uint8_t RYG_PIN[3]={9,8,7}; // GPB1, GPB0, GPA7
const char RYG_NAME[3]={'R','Y','G'};
uint8_t phaseRYG=3; // 3 = idle
unsigned long startRYG=0;
void ledOff(){
  for(uint8_t pin: RYG_PIN) mcp.digitalWrite(pin,LOW);
}
void testRYG(unsigned long now){
  if(!mOK) return;
  if(Serial.available()){
    int c=Serial.read();
    if(c=='X' || c=='x'){
      phaseRYG=3;
      ledOff();
      Serial.println("RYG OFF");
      return;
    }
    if((c=='T' || c=='t') &amp;&amp; phaseRYG==3){
      phaseRYG=0;
      startRYG=now;
      ledOff();
      mcp.digitalWrite(RYG_PIN[0],HIGH);
      Serial.println("TEST R");
    }
  }
  if(phaseRYG&lt;3 &amp;&amp; now-startRYG&gt;=1000UL){
    ledOff();
    ++phaseRYG;
    if(phaseRYG&lt;3){
      startRYG=now;
      mcp.digitalWrite(RYG_PIN[phaseRYG],HIGH);
      Serial.printf("TEST %c\n",RYG_NAME[phaseRYG]);
    }else Serial.println("RYG OFF");
  }
}
void setup(){
  // GPIO hanya sinyal; daya beban dicabut secara fisik.
  for(int pin: {25,26,27}){
    pinMode(pin,OUTPUT); digitalWrite(pin,LOW);
  }
  pinMode(33,INPUT_PULLUP); // tambah pull-up 10k eksternal
  Serial.begin(115200);
  Wire.begin(21,22); Wire.setClock(100000);
  Wire.setTimeOut(50);
  Serial.println("I2C scan:");
  for(uint8_t a=1;a&lt;127;a++){
    Wire.beginTransmission(a);
    if(Wire.endTransmission()==0) Serial.printf("0x%02X\n",a);
  }
  mOK=mcp.begin_I2C(0x20);
  if(mOK){
    for(uint8_t pin: RYG_PIN){
      mcp.digitalWrite(pin,LOW); mcp.pinMode(pin,OUTPUT);
    }
    for(auto pin: rows) mcp.pinMode(pin,INPUT);
    for(auto pin: cols) mcp.pinMode(pin,INPUT_PULLUP);
  }
  Wire.beginTransmission(OLED_ADDR);
  bool ack=(Wire.endTransmission()==0);
  oOK=ack &amp;&amp; oled.begin(SSD1306_SWITCHCAPVCC,OLED_ADDR);
  Serial.printf("DIAG READY MCP=%d OLED=%d\n",mOK,oOK);
  if(oOK){
    oled.clearDisplay(); oled.setTextColor(SSD1306_WHITE);
    oled.setTextSize(1); oled.setCursor(0,0);
    oled.print("DIAG: beban OFF"); oled.display();
  }
}
char scanKey(){
  if(!mOK) return 0;
  int count=0; char result=0;
  for(int r=0;r&lt;4;r++){
    mcp.digitalWrite(rows[r],LOW);
    mcp.pinMode(rows[r],OUTPUT);
    delayMicroseconds(100);
    for(int col=0;col&lt;3;col++){
      if(mcp.digitalRead(cols[col])==LOW){
        count++; result=keys[r][col];
      }
    }
    mcp.pinMode(rows[r],INPUT); // high-impedance, bukan HIGH
  }
  return count==1 ? result : 0; // tolak multi-key
}
void loop(){
  unsigned long now=millis();
  testRYG(now);
  char raw=scanKey();
  if(raw!=lastRaw){lastRaw=raw;changed=now;}
  if(now-changed&gt;=25 &amp;&amp; raw!=stable){
    stable=raw;
    if(stable){
      Serial.printf("KEY=%c\n",stable);
      if(oOK){
        oled.clearDisplay(); oled.setCursor(0,0);
        oled.print("KEY="); oled.print(stable); oled.display();
      }
    }
  }
  bool pr=digitalRead(33);
  if(pr!=parkRaw){parkRaw=pr;parkChanged=now;}
  if(now-parkChanged&gt;=20 &amp;&amp; pr!=parkStable){
    parkStable=pr;
    Serial.println(pr==LOW ? "PARK" : "NOT PARK");
  }
  delay(5);
}</code></pre><h3>Jika tidak sesuai</h3><div aria-label="Tabel teknis; geser mendatar jika diperlukan"><table><thead><tr><th scope="col">Gejala</th><th scope="col">Periksa saat daya dicabut</th></tr>
</thead><tbody><tr><td>MCP=0</td><td>VIN/GND, SDA/SCL, alamat, reset dan jumper; board harus MCP23017, bukan PCF8574.</td></tr>
<tr><td>OLED=0 / kosong</td><td>Alamat scanner, mode I²C, urutan header, controller SSD1306 dan konfigurasi resolusi.</td></tr>
<tr><td>Tombol salah</td><td>Mapping pita R/C; jangan ubah banyak hal sekaligus. Multi-key sengaja ditolak.</td></tr>
<tr><td>PARK tidak berubah</td><td>Kontak NO/COM, pull-up 3,3 V, kontinuitas kabel. Input pin 33 bukan pin header nomor 33.</td></tr>
</tbody></table></div></details>
<details id="latihan-pc" open><summary>Latihan rekaman · Laptop saja atau laptop dengan panel dan C110</summary><aside><b>Status verifikasi.</b> Latihan ini dipertahankan untuk belajar. API FactoryLens produksi dan firmware penuh BELUM TERVERIFIKASI; hasil simulasi bukan bukti seluruh unit sudah terintegrasi.</aside>
</div>

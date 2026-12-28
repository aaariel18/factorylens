// PanelUSB • FactoryLens OP1 / ESP32 klasik, MCP23017, OLED SSD1306 128x64.
// PanelUSB 2.1.1 • X1 GVS 3V3. L1 common GND, satu resistor 1k per warna.
// Lepaskan motor dan pompa. Nomor LED di bawah adalah indeks MCP, bukan GPIO.
#include <Arduino.h>
#include <atomic>
#include <Preferences.h>
#include <initializer_list>
#include <Wire.h>
#include <Adafruit_MCP23X17.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
Adafruit_MCP23X17 io;
Adafruit_SSD1306 oled(128,64,&Wire,-1,100000UL,100000UL);
// GPIO = label P pada X1, bukan nomor urut header.
constexpr int FL_SDA=21, FL_SCL=22, FL_AIN1=25, FL_AIN2=26, FL_PUMP=27, FL_PARK=33;
constexpr uint64_t flMask=(1ULL<<FL_SDA)|(1ULL<<FL_SCL)|(1ULL<<FL_AIN1)|
  (1ULL<<FL_AIN2)|(1ULL<<FL_PUMP)|(1ULL<<FL_PARK);
static_assert(__builtin_popcountll(flMask)==6, "GPIO FactoryLens bentrok");
static_assert(FL_SDA==21 && FL_SCL==22 && FL_AIN1==25 && FL_AIN2==26 &&
              FL_PUMP==27 && FL_PARK==33, "Periksa wiring OP1 38P");
const uint8_t OLED_ADDR=0x3C;
const char keys[4][4]={"123","456","789","*0#"};
// MCP GPA0..3 baris, GPA4..6 kolom, GPA7 hijau, GPB0 kuning, GPB1 merah.
const int HIJAU=7, KUNING=8, MERAH=9;
static_assert(HIJAU==7 && KUNING==8 && MERAH==9, "Periksa L1 dan keypad");
unsigned long lastRx=0;
String state="";
// Parameter awal simulasi meja, bukan kalibrasi mesin.
struct Settings {
  uint16_t tag=0x2101, ms[4]={250,600,2500,200};
  bool valid() const {
    return tag==0x2101 && ms[0]>=50 && ms[0]<=500 && ms[0]%25==0 &&
      ms[1]>=100 && ms[1]<=1000 && ms[1]%50==0 &&
      ms[2]>=500 && ms[2]<=4000 && ms[2]%100==0 &&
      ms[3]>=100 && ms[3]<=500 && ms[3]%25==0 && ms[2]>=ms[1]+200;
  }
};
static_assert(sizeof(Settings)==10,"NVS layout");
Settings activeCfg,editCfg;
bool cfgOK=false,menu=false,review=false,dirtyScreen=true;
uint8_t item=0;
uint32_t touched=0;
const char* note="";
bool loadCfg(){
  Preferences p;
  if(!p.begin("factorylens",false)) return false;
  Settings x;
  bool exists=p.isKey("timing");
  bool ok=!exists || (p.getBytesLength("timing")==sizeof(x) &&
    p.getBytes("timing",&x,sizeof(x))==sizeof(x) && x.valid());
  p.end();
  if(ok) activeCfg=x;
  return ok;
}
bool saveCfg(){
  if(!editCfg.valid()) return false;
  Preferences p;
  if(!p.begin("factorylens",false)) return false;
  bool ok=p.putBytes("timing",&editCfg,sizeof(editCfg))==sizeof(editCfg);
  p.end();
  return ok && loadCfg() && !memcmp(&activeCfg,&editCfg,sizeof(editCfg));
}

constexpr uint32_t LINK_MS=1500, ARM_MS=3000;
enum Phase {IDLE, SPRAY, EXIT_PARK, RETURN_PARK, SETTLE, LOCKED};
struct Motion {
  Settings cfg;
  Phase phase=IDLE;
  bool raw=false,park=false,valid=false,combo=false;
  uint32_t edge=0,start=0;
  void tick(uint32_t now,bool pressed,int cmd,bool healthy){
    if(pressed!=raw){raw=pressed;edge=now;}
    if(now-edge>=20){park=raw;valid=true;}
    bool home=valid && park && raw && now-edge>=20;
    if(phase==LOCKED) return;
    if(phase==IDLE){
      if(cmd<1 || cmd>3) return;
      if(!healthy || !home){phase=LOCKED;return;}
      combo=cmd==3; start=now; phase=cmd==1?EXIT_PARK:SPRAY;
    }
    if(!healthy || cmd<0){phase=LOCKED;return;}
    uint32_t age=now-start;
    switch(phase){
      case SPRAY:
        if(!home){phase=LOCKED;break;}
        if(age>=cfg.ms[0]){phase=combo?EXIT_PARK:IDLE;start=now;}
        break;
      case EXIT_PARK:
        if(age>=cfg.ms[1]) phase=LOCKED;
        else if(!park) phase=RETURN_PARK;
        break;
      case RETURN_PARK:
        if(age>=cfg.ms[2]) phase=LOCKED;
        else if(raw){phase=SETTLE;start=now;}
        break;
      case SETTLE:
        if(age>=cfg.ms[3]) phase=home?IDLE:LOCKED;
        break;
      default:break;
    }
  }
  bool motor()const{return phase==EXIT_PARK || phase==RETURN_PARK;}
  bool pump()const{return phase==SPRAY;}
};
// Satu task menulis GPIO aktuator, terpisah dari OLED dan keypad I2C.
std::atomic<int> requestOp{0},modeNow{IDLE};
std::atomic<bool> atHome{false},allowed{false};
std::atomic<uint32_t> rxTick{0},uiTick{0};
bool armed=false;
uint32_t armedAt=0;
void driveTask(void*){
  Motion m;
  for(;;){
    int cmd=requestOp.exchange(0);
    uint32_t rx=rxTick.load(),ui=uiTick.load();
    uint32_t t=millis();
    bool ok=allowed.load() && t-rx<LINK_MS && t-ui<400;
    if(cmd>0) m.cfg=activeCfg;
    m.tick(t,digitalRead(FL_PARK)==LOW,cmd,ok);
    if(!m.pump()) digitalWrite(FL_PUMP,LOW);
    digitalWrite(FL_AIN2,LOW);
    digitalWrite(FL_AIN1,m.motor()?HIGH:LOW);
    if(m.pump()) digitalWrite(FL_PUMP,HIGH);
    atHome=m.valid && m.park && m.raw;
    modeNow=int(m.phase);
    vTaskDelay(pdMS_TO_TICKS(2)+1);
  }
}
bool usable(){
  return (state=="SERVIS" || state=="REKAM") && millis()-lastRx<LINK_MS;
}
bool serviceIdle(){
  return state=="SERVIS" && usable() && modeNow.load()==IDLE && requestOp.load()==0;
}
void closeMenu(){
  menu=false;review=false;armed=false;dirtyScreen=true;
  allowed=false;
}
void editKey(char key){
  if(key=='#' || !serviceIdle()){closeMenu();return;}
  touched=millis();dirtyScreen=true;
  if(review){
    if(key=='*'){
      cfgOK=saveCfg();
      note=cfgOK?"TERSIMPAN # KELUAR":"NVS GAGAL # KELUAR";
      review=false;
    }
    return;
  }
  note="";
  if(key=='2') item=(item+3)%4;
  if(key=='8') item=(item+1)%4;
  if(key=='0'){editCfg=Settings();note="DRAF DEFAULT";}
  if(key=='4'||key=='6'){
    const int lo[]={50,100,500,100},hi[]={500,1000,4000,500},step[]={25,50,100,25};
    int v=editCfg.ms[item]+(key=='4'?-step[item]:step[item]);
    if(v>=lo[item] && v<=hi[item]) editCfg.ms[item]=v;
    else note="BATAS NILAI";
  }
  if(key=='*'){
    if(editCfg.valid()) review=true;
    else note="SIKLUS < LEPAS+200";
  }
}
void drawMenu(){
  oled.clearDisplay();oled.setTextSize(1);oled.setCursor(0,0);
  oled.println(review?"SIMPAN KE ESP32?":"KALIBRASI        ms");
  const char* label[]={"Semprot","Lepas","Siklus","Stabil"};
  for(int i=0;i<4;i++) oled.printf("%c %-8s %4u\n",i==item?'>':' ',label[i],unsigned(editCfg.ms[i]));
  oled.println(review?"* YA     # BATAL":"2/8 PILIH  4/6 -/+");
  oled.println(review?"OUTPUT OFF":"* CEK   # KELUAR");
  oled.println(note);oled.display();
}
void handleKey(char key){
  if(menu){editKey(key);return;}
  if(key=='8' && serviceIdle() && !armed){
    allowed=false;menu=true;review=false;dirtyScreen=true;
    editCfg=activeCfg;item=0;touched=millis();note=cfgOK?"0 DEFAULT":"NVS! CEK LALU SIMPAN";
    return;
  }
  int phase=modeNow.load();
  if(key=='#'){
    armed=false;
    if(phase!=IDLE && phase!=LOCKED) requestOp=-1;
  }else if(armed){
    armed=false;
    if(phase==IDLE && usable() && atHome && millis()-armedAt<ARM_MS &&
       key>='1' && key<='3') requestOp=int(key-'0');
    return;
  }else if(key=='9' && cfgOK && allowed && usable() && atHome && phase==IDLE){
    armed=true;armedAt=millis();return;
  }
  if(state=="SIAP" || state.startsWith("KODE ") || state=="MULAI" || state=="REKAM"){
    Serial.print("KEY ");Serial.println(key);
  }
}
void tampil(const String& s) {
  static int prev=-1;
  if(menu && s!="SERVIS") closeMenu();
  if(menu){
    if(dirtyScreen){drawMenu();dirtyScreen=false;prev=-1;}
    return;
  }
  if(dirtyScreen){prev=-1;dirtyScreen=false;}
  int phase=modeNow.load();
  int info=phase*4+int(atHome.load())*2+int(armed);
  if (s==state && info==prev) return;
  prev=info;
  state=s;
  io.digitalWrite(HIJAU, LOW);
  io.digitalWrite(KUNING, LOW);
  io.digitalWrite(MERAH, LOW);
  if(!cfgOK || phase==LOCKED) io.digitalWrite(MERAH,HIGH);
  else if (s=="REKAM") io.digitalWrite(HIJAU,HIGH);
  else if (s=="GAGAL" || s=="PUTUS") io.digitalWrite(MERAH,HIGH);
  else if (s!="SELESAI") io.digitalWrite(KUNING,HIGH);
  oled.clearDisplay();
  oled.setCursor(0,0);
  oled.setTextSize(1);
  oled.println("FACTORYLENS / CNC-07");
  oled.setTextSize(2);
  oled.setCursor(0,20);
  oled.println(state);
  oled.setTextSize(1);
  oled.setCursor(0,49);
  const char* msg[]={"SIAP","POMPA","KELUAR","KEMBALI","CEK PARK","FAULT S1 OFF RESET"};
  if(!cfgOK) oled.println("NVS ERROR SERVIS 8");
  else if(phase!=IDLE) oled.println(msg[phase]);
  else if(armed) oled.println("1 WIP 2 AIR 3 CUCI");
  else oled.println(atHome?"PARKIR":"LEPAS");
  oled.display();
}
void setup() {
  Serial.begin(115200);

  for (int p : {FL_AIN1,FL_AIN2,FL_PUMP}) {pinMode(p,OUTPUT); digitalWrite(p,LOW);}
  pinMode(FL_PARK,INPUT_PULLUP);
  cfgOK=loadCfg();
  Wire.begin(FL_SDA,FL_SCL);
  Wire.setClock(100000); Wire.setTimeOut(50);
  if (!io.begin_I2C(0x20,&Wire)) {
    while(true){Serial.println("ERR MCP"); delay(1500);}
  }
  for(int j=0;j<7;j++) io.pinMode(j,INPUT_PULLUP);
  for(int j=7;j<=9;j++){io.digitalWrite(j,LOW);io.pinMode(j,OUTPUT);}
  Wire.beginTransmission(OLED_ADDR);
  if (Wire.endTransmission()!=0 || !oled.begin(SSD1306_SWITCHCAPVCC,OLED_ADDR,true,false)) {
    io.digitalWrite(MERAH,HIGH);
    while(true){Serial.println("ERR OLED"); delay(1500);}
  }
  oled.setTextColor(SSD1306_WHITE);
  if(xTaskCreate(driveTask,"drive",3072,nullptr,3,nullptr)!=pdPASS){
    while(true){Serial.println("ERR TASK");delay(1000);}
  }
  tampil("TUNGGU USB");
  Serial.println("HELLO OP1");
  lastRx=millis();
}
char readKey() {
  char result = 0; int count=0;
  for (int r=0; r<4; r++) {
    io.digitalWrite(r, LOW);
    io.pinMode(r, OUTPUT);
    delayMicroseconds(100);
    for (int c=0; c<3; c++) {
      if (io.digitalRead(4+c)==LOW) { ++count; result = keys[r][c]; }
    }
    io.pinMode(r, INPUT_PULLUP);
  }
  if(count>1) armed=false;
  return count==1 ? result : 0;
}


// Hanya status lengkap dari rekam.py yang memperbarui waktu koneksi.
void terima(const String& s) {
  if(s=="END" && state=="SERVIS"){allowed=false;armed=false;tampil("PUTUS");return;}
  bool kode=s.startsWith("KODE ") && (s.length()==6 || s.length()==7)
    && isDigit(s[5]) && (s.length()==6 || isDigit(s[6]));
  if (!(kode || s=="SERVIS" || s=="SIAP" || s=="MULAI" || s=="REKAM" ||
        s=="SIMPAN" || s=="GAGAL" || s=="SELESAI")) return;
  if (s=="REKAM" && state!="MULAI" && state!="REKAM") return;
  if (s=="SELESAI" && state!="SIMPAN") return;
  if(state!=s) armed=false;
  lastRx=millis();rxTick=lastRx;
  allowed=cfgOK && !menu && (s=="SERVIS" || s=="REKAM");
  tampil(s);
}
void loop() {
  static char last=0, buf[24];
  static size_t pos=0;
  static bool discard=false;
  for(int i=0; i<64 && Serial.available(); ++i){
    int c=Serial.read();
    if(c=='\n'){
      buf[pos]=0;
      if(!discard && pos>2 && buf[0]=='S' && buf[1]==' ') terima(String(buf+2));
      pos=0; discard=false;
    }else if(c!='\r'){
      if(c<32 || c>126 || pos>=sizeof(buf)-1) discard=true;
      else buf[pos++]=char(c);
    }
  }
  if (state!="SELESAI" && state!="GAGAL" && millis()-lastRx>4500UL)
    tampil("PUTUS");
  if(menu && (!serviceIdle() || millis()-touched>=60000UL)) closeMenu();
  char key=readKey();
  if (key!=last) {
    delay(28);
    if(key==readKey()){
      if(key && !last) handleKey(key);
      last=key;
    }
  }
  if(!usable() || !atHome || millis()-armedAt>=ARM_MS) armed=false;
  tampil(state);
  uiTick=millis();
  delay(5);
}

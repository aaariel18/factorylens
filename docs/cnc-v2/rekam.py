"""FactoryLens 2.2 | PanelUSB 2.1.1 | Local MJPEG recorder."""
import os
os.environ['OPENCV_LOG_LEVEL']='SILENT'
os.environ['OPENCV_FFMPEG_LOGLEVEL']='-8'
os.environ['OPENCV_FFMPEG_CAPTURE_OPTIONS']='rtsp_transport;tcp'
import argparse, csv, ipaddress, sys, shutil, time
from datetime import datetime
from getpass import getpass
from pathlib import Path
from urllib.parse import quote
import cv2
import numpy as np
import serial

def waktu():
    return datetime.now().astimezone().isoformat(timespec='seconds')

def simpan(root, nama, mulai, jumlah, hasil, akhir):
    csvfile=root/'laporan.csv'
    baru=not csvfile.exists() or not csvfile.stat().st_size
    with csvfile.open('a',encoding='utf-8',newline='') as h:
        w=csv.writer(h)
        if baru: w.writerow(['mesin','profil','mulai','akhir','file','frame','hasil'])
        w.writerow(['CNC-07','07',mulai,akhir,nama,jumlah,hasil])

def cek(path,n,pulse,minimum=2):
    if not path.exists() or n<minimum: return False
    view=cv2.VideoCapture(str(path))
    try:
        total=0
        while total<=n:
            ok,im=view.read()
            if not ok or im is None: break
            total+=1
            pulse("SIMPAN")
        return total==n
    finally:
        view.release()

from concurrent.futures import ThreadPoolExecutor
from collections import deque

class Session:
    def __init__(self,root,pool,now,trial):
        self.root,self.pool,self.start,self.trial=root,pool,now,trial
        self.name='CNC07_07_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        self.pending=deque()
        self.writer=None
        self.index=0
        self.next=now
        self.partial=False
        self.logged=False

    def collect(self,wait=False,pulse=None):
        while self.pending:
            job,path,start,n,end,cut=self.pending[0]
            if not wait and not job.done(): return
            while not job.done():
                if pulse: pulse('SIMPAN')
                time.sleep(.05)
            try: good=job.result()
            except Exception: good=False
            self.partial |= not good or cut
            label='PERIKSA' if not good or cut else ('UJI' if self.trial else 'OK')
            simpan(self.root,path.name,start,n,label,end)
            self.pending.popleft()
            self.logged=True
            print(path.name,n,label,flush=True)
            if not good and not wait: raise RuntimeError('Verifikasi AVI gagal')

    def close_part(self,cut=False):
        if self.writer is None: return
        self.writer.release()
        self.writer=None
        job=self.pool.submit(cek,self.path,self.n,lambda s:None,1 if self.index>1 else 2)
        self.pending.append((job,self.path,self.begin,self.n,waktu(),cut))

    def write(self,frame,t,span):
        self.collect()
        if t+0.0001<self.next: return False
        if shutil.disk_usage(self.root).free<128*1024**2:
            raise RuntimeError('Ruang hampir habis')
        if self.writer is not None and t-self.part>=span:
            self.close_part()
        if self.writer is None:
            if len(self.pending)>3: raise RuntimeError('Verifikasi disk tertinggal')
            self.index+=1
            self.path=self.root/(self.name+f'_p{self.index:04d}.avi')
            if self.path.exists(): raise FileExistsError()
            self.size=frame.shape[:2][::-1]
            self.begin=waktu()
            self.part=t
            self.n=0
            self.writer=cv2.VideoWriter(str(self.path),cv2.VideoWriter_fourcc(*'MJPG'),10.0,self.size)
            if not self.writer.isOpened(): raise RuntimeError('AVI gagal dibuka')
            self.initial=self.path.stat().st_size
        if frame.shape[:2][::-1]!=self.size: raise RuntimeError('Resolusi berubah')
        self.writer.write(frame)
        self.n+=1
        self.next=max(self.next+.1,t+.001)
        return self.path.stat().st_size>self.initial

    def finish(self,cut,pulse=None):
        self.close_part(cut)
        self.collect(True,pulse)
        return self.logged and not self.partial and not cut

def connect(url):
    return cv2.VideoCapture(url,cv2.CAP_FFMPEG,
        [cv2.CAP_PROP_OPEN_TIMEOUT_MSEC,6500,cv2.CAP_PROP_READ_TIMEOUT_MSEC,2500])

def main():
    ap=argparse.ArgumentParser(description='FactoryLens 2.2 | 07 * mulai, # simpan')
    g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--uji',action='store_true',help='Simulasi tiga detik')
    g.add_argument('--port',help='COM5 atau /dev/ttyUSB0')
    ap.add_argument('--durasi',type=int,default=0,help='detik per sesi, 0 sampai #')
    ap.add_argument('--segmen',type=int,default=10,help='menit per AVI (1-15)')
    a=ap.parse_args()
    if a.durasi<0 or not 1<=a.segmen<=15: ap.error('Durasi >= 0, segmen 1-15')
    root=Path('hasil-uji' if a.uji else 'rekaman')
    root.mkdir(exist_ok=True)
    cam=usb=session=None
    pool=ThreadPoolExecutor(max_workers=1)
    state=''; last=0
    def status(s):
        nonlocal state,last
        t=time.monotonic()
        if s!=state or t-last>.65:
            if usb: usb.write(('S '+s+'\n').encode('ascii'))
            if state!=s: print(s,flush=True)
            state,last=s,t
    try:
        if not a.uji:
            ip=ipaddress.IPv4Address(input('IP lokal Tapo, tanpa port > ').strip())
            if not any(ip in ipaddress.ip_network(s) for s in ('10.0.0.0/8','172.16.0.0/12','192.168.0.0/16')):
                raise ValueError('IP privat diperlukan')
            user=quote(input('Akun kamera lokal > ').strip(),safe='')
            if not sys.stdin.isatty(): raise ValueError('Terminal diperlukan')
            pwd=quote(getpass('Kata sandi kamera > '),safe='')
            if not user or not pwd: raise ValueError('Kredensial kosong')
            url=f'rtsp://{user}:{pwd}@{ip}:554/stream2'
            del pwd,user
            usb=serial.Serial(a.port,115200,timeout=.12,write_timeout=1)
            time.sleep(2.3)
        kode=''; i=0; retries=0
        while True:
            key=''
            if a.uji:
                frame=np.full((360,640,3),(53,48,14),np.uint8)
                cv2.putText(frame,'UJI / CNC-07 / %03d'%i,(32,185),cv2.FONT_HERSHEY_SIMPLEX,1.48,(155,229,235),3)
                key={2:'0',4:'7',6:'*',8:'*',36:'#'}.get(i,'')
                t=i/10; i+=1
                if i>42: raise RuntimeError('Simulasi gagal')
            else:
                if cam is None: cam=connect(url)
                ok,frame=cam.read()
                if not ok or frame is None:
                    status('GAGAL')
                    if session:
                        session.finish(True)
                        session=None
                    cam.release(); cam=None; kode=''
                    retries+=1
                    if retries>3: raise RuntimeError('RTSP gagal')
                    print('RTSP putus. Coba sambung ulang',retries,'/3. Setelah SIAP mulai lagi dengan 07*.')
                    time.sleep(2)
                    continue
                if retries: usb.reset_input_buffer()
                retries=0
                t=time.monotonic()
                if usb.in_waiting:
                    line=usb.readline().decode('ascii','ignore').strip()
                    if line.startswith('ERR ') or (line=='HELLO OP1' and session):
                        raise RuntimeError('Panel bermasalah')
                    if len(line)==5 and line.startswith('KEY '): key=line[-1]
            if session is None:
                if key.isdigit(): kode=(kode+key)[-2:]
                if key=='#': kode=''
                if key=='*' and kode!='07': kode='';print('Pilih 0 lalu 7 dahulu.')
                if key!='*' or kode!='07':
                    status('KODE '+kode if kode else 'SIAP')
                    continue
                if shutil.disk_usage(root).free<512*1024**2: raise RuntimeError('Sediakan 512 MiB')
                session=Session(root,pool,t,a.uji)
                status('MULAI')
            if key=='#' or (not a.uji and a.durasi and t-session.start>=a.durasi):
                status('SIMPAN')
                good=session.finish(False,status)
                session=None
                if not good: raise RuntimeError('Periksa AVI')
                status('SELESAI')
                if a.uji: return 0
                kode=''
                cam.release();cam=None
                time.sleep(2)
                usb.reset_input_buffer()
                continue
            if session.write(frame,t,a.segmen*60): status('REKAM')
            else: status(state)
    except KeyboardInterrupt:
        if session is None: return 0
        print('Sesi dihentikan. Periksa bagian terakhir.')
        return 1
    except Exception as e:
        print('Terhenti:',str(e) if type(e) is RuntimeError else type(e).__name__)
        return 1
    finally:
        if usb:
            try:
                if state not in ("SIAP","SELESAI"): status('GAGAL')
            except Exception: pass
            usb.close()
        if cam is not None: cam.release()
        if session:
            try: session.finish(True)
            except Exception: print('Periksa AVI dan izin laporan.csv.')
        pool.shutdown()
if __name__=='__main__': sys.exit(main())

"""Penghubung latihan. Membaca KEY dari stdin, tidak membuka port atau mengirim perintah mesin."""
import workshop as w
import sys
from pathlib import Path
from contextlib import closing
w.DB=Path(__file__).with_name('panel-lab.sqlite3')
w.init()
with closing(w.connect()) as db:
    j='SPK-053'
    def emit(kind,role,uid,**kw):
        with db:
            print(kind,w.action(db,role,dict(job=j,kind=kind,uid='replay-'+uid,
                actor=['','Admin','Bima','Ayu','IT'][role],**kw)))
    emit('job',1,'job',code='12',title='Insert B')
    emit('program',2,'rev',name='INSERT_B.txt',body='CONTOH INSERT B')
    emit('approve',1,'approve',rev='1')
    code=''; active=False
    for line in sys.stdin:
        if not line.startswith('KEY '):continue
        key=line.strip()[4:]
        if len(key)!=1:continue
        if key in '0123456789' and not active:code=(code+key)[-2:]
        elif key=='*' and not active and code=='12':
            emit('start',3,'start',code=code); active=True
        elif key=='#':
            if active:
                emit('stop',3,'stop',qty='1')
                break
            code=''
    print('Status latihan panel:',w.jobs(db)[0]['state'])

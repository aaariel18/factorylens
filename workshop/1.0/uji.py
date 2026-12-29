import workshop as w
from pathlib import Path
import tempfile,sqlite3
from contextlib import closing
from xml.etree import ElementTree
with tempfile.TemporaryDirectory() as folder:
    w.DB=Path(folder)/'uji.sqlite3'
    w.init()
    with closing(w.connect()) as db:
        def send(r,k,u,ok=True,**data):
            try:
                with db:
                    result=w.action(db,r,dict(job='SPK-053',actor='Uji',kind=k,uid=u,**data))
            except (ValueError,sqlite3.IntegrityError):
                if ok:raise
                return
            assert ok
            return result
        send(1,'job','1',code='12',title='Insert B')
        send(3,'start','2',False,code='12')
        send(2,'program','3',name='a.txt',body='SIM A')
        send(1,'approve','4',rev='1')
        send(2,'program','5',name='b.txt',body='SIM B')
        send(1,'approve','6',False,rev='1')
        send(1,'approve','7',rev='2')
        send(3,'start','8',False,code='13')
        send(3,'start','9',code='12')
        assert send(3,'start','9',code='12')=='Duplikat diabaikan'
        send(3,'start','9',False,code='13')
        send(2,'program','10',False,name='c.txt',body='SIM C')
        send(3,'point','11',note='Proses')
        send(4,'gap','12',seconds='5')
        send(3,'stop','13',qty='2')
        assert w.jobs(db)[0]['state']=='TINJAU'
        send(4,'check','14',note='Periksa kamera')
        assert w.jobs(db)[0]['state']=='DICATAT'
        for t in w.EXPORT:assert b'SPK-053' in w.report(db,t,'SPK-053')
        for r in range(5):
            ElementTree.fromstring(w.visual(db,r,'SPK-053'))
            assert 'SPK-053' in w.page(db,r,'SPK-053')
        print('LULUS: revisi, kode, duplikat, jeda, tinjauan, 4 CSV dan 5 tampilan.')

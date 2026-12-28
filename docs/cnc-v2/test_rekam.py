"""Offline test: real MJPEG files with simulated USB, camera and elapsed time."""
import rekam as r, tempfile, os, sys, csv, unittest
from unittest.mock import patch
from pathlib import Path
from types import SimpleNamespace
class Test(unittest.TestCase):
 def run_case(self,keys,stop,fail=(),duration=0,segment=10,low=0):
    self.i=-1
    self.status=[]
    self.resets=0
    self.frame=r.np.zeros((180,320,3),r.np.uint8)
    def read():
        self.i+=1
        if self.i>=stop: raise KeyboardInterrupt
        self.frame[:]=r.np.random.default_rng(self.i).integers(0,255,self.frame.shape,dtype=r.np.uint8)
        return self.i not in fail,self.frame
    self.read=read
    self.in_waiting=True
    self.readline=lambda: ('KEY '+keys[self.i] if self.i in keys else '').encode()
    self.write=lambda s:self.status.append(s.decode().strip())
    self.release=self.close=lambda:None
    self.reset_input_buffer=lambda:setattr(self,'resets',self.resets+1)
    clock=SimpleNamespace(monotonic=lambda:self.i/10,sleep=lambda n:None if n>=1 else __import__('time').sleep(.001))
    here=os.getcwd()
    with tempfile.TemporaryDirectory() as tmp, patch.object(r,'time',clock),patch.object(r,'connect',lambda url:self),patch.object(r.serial,'Serial',lambda *a,**kw:self),patch.object(r,'getpass',lambda _: 'test'),patch('builtins.input',side_effect=['192.168.2.51','lab']),patch.object(sys.stdin,'isatty',return_value=True),patch.object(sys,'argv',['rekam.py','--port','test','--durasi',str(duration),'--segmen',str(segment)]),patch.object(r.shutil,'disk_usage',lambda p:SimpleNamespace(free=1 if low and self.i>=low else 2**32)):
        try:
            os.chdir(tmp)
            rc=r.main()
            with open('rekaman/laporan.csv') as f: rows=list(csv.DictReader(f))
            for row in rows:
                assert r.cek(Path('rekaman')/row['file'],int(row['frame']),lambda _:None,1)
            return rc,[(int(x['frame']),x['hasil']) for x in rows]
        finally: os.chdir(here)
 def test_long(self):
    self.assertEqual(self.run_case({0:'0',1:'7',2:'*',652:'#',658:'0',659:'7',660:'*',700:'#'},706),(0,[(650,'OK'),(40,'OK')]))
    self.assertIn("S REKAM",self.status)
    self.assertEqual(self.status.count('S SELESAI'),2)
 def test_segments(self):
    self.assertEqual(self.run_case({0:'0',1:'7',2:'*'},660,duration=65,segment=1),(0,[(600,'OK'),(50,'OK')]))
 def test_recovery(self):
    self.assertEqual(self.run_case({0:'0',1:'7',2:'*',25:'0',26:'7',27:'*',47:'#'},50,(22,)),(0,[(20,'PERIKSA'),(20,'OK')]))
    self.assertIn('S GAGAL',self.status)
 def test_disk(self):
    self.assertEqual(self.run_case({0:'0',1:'7',2:'*'},50,low=22),(1,[(20,'PERIKSA')]))
if __name__=='__main__': unittest.main()

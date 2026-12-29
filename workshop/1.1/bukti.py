"""Verifikasi salinan CSV dan AVI V.2 tanpa mengubah database Workshop."""
import csv, hashlib, json, sqlite3, subprocess, sys
from pathlib import Path

def main():
    if len(sys.argv) != 4:
        raise SystemExit('Gunakan: python bukti.py SPK-053 laporan.csv contoh.avi')
    job, report, clip = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    db = Path(__file__).resolve().with_name('latihan.sqlite3')
    con = sqlite3.connect(db.as_uri() + '?mode=ro', uri=True)
    row = con.execute('SELECT machine,code,state FROM job WHERE id=?',(job,)).fetchone()
    con.close()
    if not row:
        raise SystemExit('SPK tidak ada. Buat dahulu di aplikasi.')
    with report.open(encoding='utf-8-sig',newline='') as f:
        matches = [r for r in csv.DictReader(f) if r['file']==clip.name]
    if len(matches)!=1:
        raise SystemExit('Nama AVI harus cocok dengan tepat satu baris CSV.')
    r = matches[0]
    if clip.suffix.lower()!='.avi' or not clip.is_file():
        raise SystemExit('Pilih satu AVI lokal.')
    cmd=['ffprobe','-v','error','-select_streams','v:0','-count_frames',
         '-show_entries','stream=nb_read_frames,duration','-of','json',str(clip.resolve())]
    result=subprocess.run(cmd,capture_output=True,text=True,check=True,timeout=120)
    stream=json.loads(result.stdout)['streams'][0]
    frames=int(stream['nb_read_frames'])
    if result.stderr.strip() or frames<=0 or frames!=int(r['frame']):
        raise SystemExit('TINJAU: dekode atau jumlah frame tidak cocok.')
    with clip.open('rb') as f:
        sha=hashlib.file_digest(f,'sha256').hexdigest()
    print(job,*row)
    print('CSV:',r['mesin'],r['profil'],r['hasil'])
    print('Frame cocok:',frames,'| Detik:',stream.get('duration','?'))
    print('SHA-256:',sha)
    if r['hasil']!='OK' or (r['mesin'],r['profil'])!=row[:2]:
        print('TAHAN: simulasi atau identitas mesin/profil berbeda.')
    else:
        print('Cek rentang waktu, operator dan isi video secara manual.')
    print('Tidak ada bukti yang ditautkan otomatis.')

if __name__=='__main__':
    main()

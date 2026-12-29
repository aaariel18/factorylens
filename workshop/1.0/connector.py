"""Baca salinan CSV V.2. Cocokkan setiap baris secara manual, tanpa mengubah database."""
import csv,sys
from pathlib import Path
def scan(path):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        required={'mesin','profil','file','frame','hasil'}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError('Periksa pemisah koma dan kolom '+', '.join(sorted(required)))
        for no,x in enumerate(rows,2):
            if not x['frame'] or not x['frame'].isdigit(): raise ValueError('Periksa frame baris '+str(no))
            print(no, x['mesin'], x['profil'], Path(x['file']).name, x['frame'], x['hasil'])
if __name__=='__main__':
    scan(sys.argv[1] if len(sys.argv)>1 else 'contoh-v2.csv')

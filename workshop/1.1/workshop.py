"""FactoryLens Workshop 1.1. Latihan lokal dengan data fiktif."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit, urlencode
from pathlib import Path
from html import escape as esc
from datetime import datetime, timezone
from contextlib import closing
import csv, io, json, re, secrets, sqlite3, hashlib

HOST = '127.0.0.1:8765'
ROOT = 'http://' + HOST
DB = Path(__file__).with_name('latihan.sqlite3')
TOKEN = secrets.token_hex(24)
ROLES = ['Manajemen','Admin workshop','Programmer CNC','Operator','Administrator']
ACTIONS = [(), ('job','approve'), ('program',), ('start','point','stop'), ('gap','check')]
EXPORT = ['ringkasan','operator','programmer','perangkat']
def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')
def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    return db

def init():
    with closing(connect()) as db, db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS job(
          id TEXT PRIMARY KEY, code TEXT UNIQUE, title TEXT, machine TEXT,
          state TEXT DEFAULT 'BARU', operator TEXT DEFAULT '', qty INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS program(
          job TEXT REFERENCES job, rev INTEGER, author TEXT, name TEXT, sha TEXT,
          body TEXT, stamp TEXT, PRIMARY KEY(job,rev));
        CREATE TABLE IF NOT EXISTS event(
          seq INTEGER PRIMARY KEY, uid TEXT UNIQUE, job TEXT REFERENCES job,
          kind TEXT, actor TEXT, note TEXT, stamp TEXT, signature TEXT);
        CREATE UNIQUE INDEX IF NOT EXISTS active ON job(machine) WHERE state='AKTIF';
        """)
        if db.execute('SELECT count(*) FROM job').fetchone()[0]: return
        for num,title in [('050','Facing'),('051','Dudukan'),('052','Ukir insert')]:
            j='SPK-'+num
            db.execute("INSERT INTO job VALUES (?,?,?,?,?,?,?)",
              (j,str(int(num)-45).zfill(2),title,'CNC-01','TINJAU' if num=='052' else 'DISETUJUI','Ayu',1))
            body='SIMULASI TANPA INSTRUKSI MESIN '+num
            db.execute('INSERT INTO program VALUES (?,?,?,?,?,?,?)',
              (j,1,'Bima','CONTOH_'+num+'.txt',digest(body),body,'2026-12-29T00:00:00+00:00'))
            for k,minute,who,note in [('job',0,'Admin',title),('program',1,'Bima','r1'),('approve',2,'Admin','r1')]:
                record(db,j+k,j,k,who,note,'2026-12-29T00:0%d:00+00:00'%minute,'seed')
        for k,m in [('start',0),('point',12),('gap',30),('stop',60)]:
            record(db,'seed'+k,'SPK-052',k,'Sensor' if k=='gap' else 'Ayu',
                   {'start':'07 *','point':'Proses','gap':'360','stop':'1'}[k],
                   '2026-12-29T%02d:%02d:00+00:00'%(1+m//60,m%60),'seed')

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()
def record(db,u,j,k,a,n,t,s):
    db.execute('INSERT INTO event(uid,job,kind,actor,note,stamp,signature) VALUES(?,?,?,?,?,?,?)',
               (u,j,k,a,n,t,s))
def require(test,msg):
    if not test: raise ValueError(msg)
def label(x):
    require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 ._-]{0,27}',x),'Gunakan 1–28 huruf atau angka, spasi, titik, garis bawah atau tanda hubung.')
    return x
def action(db,r,p):
    # Satu transaksi untuk perubahan status dan catatan kejadian.
    db.execute('BEGIN IMMEDIATE')
    k=p['kind']; j=p['job']; u=p['uid']; actor=label(p['actor'])
    require(k in ACTIONS[r],'Perintah tidak tersedia pada peran ini.')
    sig=digest(json.dumps([r,p],sort_keys=True))
    old=db.execute('SELECT signature FROM event WHERE uid=?',(u,)).fetchone()
    if old:
        require(old[0]==sig,'ID perintah sudah dipakai dengan data lain.')
        return 'Duplikat diabaikan'
    t=now(); note=''
    if k=='job':
        require(re.fullmatch('SPK-[0-9]{3,6}',j) and re.fullmatch('[0-9]{2}',p['code']),'Gunakan SPK-053 dan kode dua digit yang belum dipakai.')
        note=label(p['title'])
        db.execute("INSERT INTO job(id,code,title,machine) VALUES(?,?,?,'CNC-01')",(j,p['code'],note))
    else:
        row=db.execute('SELECT * FROM job WHERE id=?',(j,)).fetchone()
        require(row,'SPK tidak ditemukan.')
        state=row['state']
        rev=db.execute('SELECT count(*) FROM program WHERE job=?',(j,)).fetchone()[0]
        if k=='program':
            require(state in ('BARU','REVISI','DISETUJUI'),'Revisi terkunci setelah mulai.')
            body=p['body']; name=label(p['name'])
            require(0<len(body.strip())<=4000,'Isi contoh program 1–4000 karakter.')
            note='r'+str(rev+1)
            db.execute('INSERT INTO program VALUES(?,?,?,?,?,?,?)',(j,rev+1,actor,name,digest(body),body,t))
            state='REVISI'
        elif k=='approve':
            require(state=='REVISI' and str(rev)==p['rev'],'Pilih revisi terbaru untuk disetujui.')
            note='r'+str(rev); state='DISETUJUI'
        elif k=='start':
            require(state=='DISETUJUI' and row['code']==p['code'],'Periksa persetujuan dan kode dua digit.')
            require(not db.execute("SELECT 1 FROM job WHERE state='AKTIF'").fetchone(),'Masih ada pekerjaan aktif.')
            note=row['code']+' *'; state='AKTIF'
            db.execute('UPDATE job SET operator=? WHERE id=?',(actor,j))
        elif k in ('point','stop'):
            require(state=='AKTIF' and actor==row['operator'],'Periksa operator dan sesi aktif.')
            if k=='point': note=label(p['note'])
            else:
                note=p['qty']; require(re.fullmatch('[0-9]{1,5}',note),'Isi jumlah hasil 0–99999.')
                db.execute('UPDATE job SET qty=? WHERE id=?',(int(note),j))
                gap=db.execute("SELECT 1 FROM event WHERE job=? AND kind='gap'",(j,)).fetchone()
                state='TINJAU' if gap else 'SELESAI'
        elif k=='gap':
            require(state=='AKTIF','Mulai pekerjaan lebih dahulu.')
            note=p['seconds']; require(re.fullmatch('[1-9][0-9]{0,4}',note),'Isi detik positif.')
        elif k=='check':
            require(state=='TINJAU','Pilih sesi TINJAU.')
            note=label(p['note']); state='DICATAT'
        db.execute('UPDATE job SET state=? WHERE id=?',(state,j))
    record(db,u,j,k,actor,note,t,sig)
    return j+' tersimpan'

def jobs(db):
    return db.execute("""SELECT j.*,coalesce(p.rev,0) rev,coalesce(p.author,'-') programmer,
    coalesce(p.name,'-') file,coalesce(p.sha,'') sha,
    (SELECT sum(CAST(note AS INTEGER)) FROM event WHERE job=j.id AND kind='gap') gap,
    (SELECT stamp FROM event WHERE job=j.id AND kind='start') mulai,
    (SELECT stamp FROM event WHERE job=j.id AND kind='stop') akhir
    FROM job j LEFT JOIN program p ON p.job=j.id AND p.rev=(SELECT max(rev) FROM program WHERE job=j.id)
    ORDER BY j.rowid DESC""").fetchall()

def report(db,kind,flt):
    require(kind in EXPORT,'Jenis laporan tidak tersedia.')
    if kind=='ringkasan': rows=jobs(db)
    elif kind=='programmer': rows=db.execute('SELECT job,rev,author,name,sha,stamp FROM program ORDER BY rowid DESC').fetchall()
    else:
        keys="('start','point','stop')" if kind=='operator' else "('gap','check')"
        rows=db.execute('SELECT job,kind,actor,note,stamp FROM event WHERE kind IN '+keys+' ORDER BY seq DESC').fetchall()
    f=io.StringIO(); out=csv.writer(f)
    if rows: out.writerow(rows[0].keys())
    for row in rows:
        if not flt or row[0]==flt: out.writerow(list(row))
    return f.getvalue().encode('utf-8-sig')

def visual(db,r,j):
    rows=jobs(db)
    a=next((x for x in rows if x['id']==j),rows[0])
    j=a['id']; gap=int(a['gap'] or 0)
    secs=None if not a['akhir'] else int((datetime.fromisoformat(a['akhir'])-datetime.fromisoformat(a['mulai'])).total_seconds())
    pct='—' if not secs or gap>secs else f'{100*(secs-gap)/secs:.0f}%'
    ev=db.execute('SELECT kind,actor,note,stamp FROM event WHERE job=? ORDER BY seq DESC',(j,)).fetchall()
    mint='#5de0bc'; ice='#91bdff'; white='#f4f8ff'; amber='#ffc978'
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="710" viewBox="0 0 1200 710" role="img" aria-label="Ringkasan '+esc(j)+'">']
    def rect(x,y,w,h,c,r=14): s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
    def txt(x,y,v,z=24,c=white,b=400):
        s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{z}" font-weight="{b}" fill="{c}">{esc(str(v))}</text>')
    def short(v,n=17): return str(v)[:n]+('…' if len(str(v))>n else '')
    rect(0,0,1200,710,'#091523',0); rect(0,0,1200,78,'#13253a',0)
    txt(32,50,'◈  FACTORYLENS',26,mint,700);txt(342,49,'Workshop    /    '+ROLES[r],25)
    txt(950,49,'SIMULASI  •  01',22,amber,700)
    txt(34,149,['Ringkasan produksi','Persetujuan pekerjaan','Riwayat program','Panel kerja operator','Kesehatan rekaman'][r],40,white,700)
    txt(843,146,'CNC-01    /    '+j,24,ice,700)
    cards=[
      [('Hasil',str(a['qty'])+' unit'),('Durasi sesi',str(secs)+' dtk' if secs!=None else '—'),('Cakupan estimasi',pct)],
      [('Jumlah SPK',len(rows)),('Perlu persetujuan',sum(x['state']=='REVISI' for x in rows)),('Perlu tinjauan',sum(x['state']=='TINJAU' for x in rows))],
      [('Programmer',short(a['programmer'],13)),('Revisi',a['rev']),('Status',a['state'])],
      [('Kode keypad',a['code']),('Operator',short(a['operator'] or '—',13)),('Status',a['state'])],
      [('Jeda dilaporkan',str(gap)+' dtk'),('Perlu tinjauan',sum(x['state']=='TINJAU' for x in rows)),('Sumber','Simulator')]][r]
    for i,(name,v) in enumerate(cards):
        x=34+i*382; rect(x,182,366,125,'#152a42');txt(x+20,222,name,22,ice);txt(x+20,272,v,30,mint if i!=2 else amber,700)
    rect(34,330,1132,343,'#112337')
    if r==0:
        txt(60,383,'Pembagian waktu sesi',28,white,700)
        txt(764,381,'Jeda laporan   '+str(gap)+' dtk',23,amber)
        rect(60,423,1078,31,'#39516a')
        if pct!='—':
            rect(60,423,1078,31,amber)
            rect(60,423,1078*(secs-gap)/secs,31,mint)
        txt(60,503,'Estimasi terliput   /   '+(str(secs-gap)+' detik' if pct!='—' else 'data belum cukup'),24,mint)
        txt(60,565,short(a['title'],24)+'    •    '+a['state'],25,white,700)
        txt(60,625,'Proporsi berdasarkan input jeda. Durasi RUN mesin belum diukur.',22,ice)
    else:
        columns=['SPK','Pekerjaan','Revisi','Status']
        tab=[[x['id'],short(x['title']),x['rev'],x['state']] for x in rows]
        if r==2:
            columns=['Revisi','Berkas','Oleh','SHA-256 awal']
            tab=[['r'+str(x[0]),short(x[1]),short(x[2],12),x[3][:12]] for x in db.execute('SELECT rev,name,author,sha FROM program WHERE job=? ORDER BY rev DESC',(j,))]
        if r in (3,4):
            columns=['Jam UTC','Peristiwa','Pengirim','Catatan']
            tab=[[x[3][11:19],x[0],short(x[1],12),short(x[2],13)] for x in ev if r==3 or x[0] in ('gap','check','start','stop')]
        for i,row in enumerate([columns]+tab[:4]):
            for x,v in zip([57,280,646,902],row):
                txt(x,383+i*62,v,21,ice if not i else (amber if v in ('gap','TINJAU') else white),700 if not i else 400)
            if i<4:rect(56,402+i*62,1086,1,'#304c63')
    return ''.join(s)+'</svg>'

def page(db,r,j,msg=''):
    rows=jobs(db); a=next((x for x in rows if x['id']==j),rows[0]); j=a['id']
    html="""<!doctype html><html lang="id"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>FactoryLens Workshop 1.1 • Lab</title><style>
    body{background:#081522;color:#edf6ff;font:17px/1.55 system-ui;margin:20px auto;max-width:1080px;padding:0 14px}
    a,button,select,input,textarea{display:inline-block;border:1px solid #467086;background:#163146;color:white;padding:10px;margin:4px;border-radius:8px;text-decoration:none;font:inherit;box-sizing:border-box;max-width:96%}
    button,.on{background:#55dfb9;color:#082236;cursor:pointer}
    label{display:block}section{background:#102338;padding:16px;margin:14px 0;border-radius:12px}
    svg{width:100%;height:auto;min-width:760px}.scroll{overflow:auto}p{color:#abcbdb;overflow-wrap:anywhere}strong{color:#ffce81}
    </style><body><strong>LAB LOKAL • Data fiktif • Pemilih peran tanpa login</strong><nav>"""
    for i,name in enumerate(ROLES):
        html+=f'<a class="{"on" if i==r else ""}" href="/?r={i}&amp;j={j}">{name}</a>'
    html+=f'</nav><p>{esc(msg)}</p><form><input type="hidden" name="r" value="{r}"><select aria-label="SPK" name="j">'
    for x in rows:
        html+='<option value="'+x['id']+'" '+('selected' if x['id']==j else '')+'>'+esc(x['id']+' / '+x['title'])+'</option>'
    html+='</select><button>Tampilkan SPK</button></form><div class="scroll">'+visual(db,r,j)+'</div>'
    html+=f'<section><b>{j} · {esc(a["title"])} · {a["state"]}</b><p>Kode {a["code"]} • {a["qty"]} unit • Jeda {a["gap"] or 0} detik • Program {esc(a["file"])} r{a["rev"]}<br>SHA-256 {a["sha"] or "—"}</p>'
    if r in (0,1):
        for typ in EXPORT:
            html+=f'<a href="/csv?r={r}&amp;type={typ}&amp;j={j}">CSV {typ}</a>'
        html+='<p>Semua pekerjaan</p>'+''.join(f'<a href="/csv?r={r}&amp;type={k}">Semua · {k}</a>' for k in EXPORT)
    html+='</section>'
    fields={'job':[('job','Nomor SPK','SPK-053'),('title','Pekerjaan','Insert B'),('code','Kode baru','12')],
      'approve':[], 'program':[('name','Nama referensi','INSERT_B.txt'),('body','Teks simulasi, tanpa kode gerak','CONTOH INSERT B')],
      'start':[('code','Kode keypad','')],'point':[('note','Tahap','Proses')],'stop':[('qty','Unit selesai','1')],
      'gap':[('seconds','Detik terputus','5')],'check':[('note','Hasil pemeriksaan','Periksa kamera')]}
    buttons={'job':'Buat SPK','approve':'Setujui revisi','program':'Simpan revisi','start':'* Mulai','point':'Tandai tahap','stop':'# Selesai','gap':'Simulasikan jeda','check':'Catat tinjauan'}
    for k in ACTIONS[r]:
        html+='<section><form method="post" action="/event">'
        hidden=dict(token=TOKEN,uid=secrets.token_hex(12),kind=k,r=r,rev=a['rev'])
        if k!='job':hidden['job']=j
        for key,val in hidden.items():html+=f'<input type="hidden" name="{key}" value="{val}">'
        actor=['','Admin','Bima','Ayu','IT'][r]
        for key,l,v in [('actor','Nama simulasi',actor)]+fields[k]:
            html+=f'<label>{l} '+(f'<textarea name="body" required>{v}</textarea>' if key=='body' else f'<input name="{key}" value="{v}" required>')+'</label>'
        html+=f'<button>{buttons[k]}</button></form></section>'
    html+='<h2>Jejak SPK • UTC</h2>'
    for x in db.execute('SELECT stamp,actor,kind,note FROM event WHERE job=? ORDER BY seq DESC',(j,)):
        html+='<p>'+esc(' · '.join(x))+'</p>'
    return html+'</body></html>'

class Web(BaseHTTPRequestHandler):
    def reply(self,data,kind='text/html; charset=utf-8',code=200):
        if isinstance(data,str): data=data.encode()
        self.send_response(code)
        self.send_header('Content-Type',kind)
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Security-Policy',"default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'")
        if kind.startswith('text/csv'): self.send_header('Content-Disposition','attachment; filename="laporan-'+parse_qs(urlsplit(self.path).query)['type'][0]+'.csv"')
        self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.headers.get('Host')!=HOST:return self.send_error(403)
        u=urlsplit(self.path); q=dict((k,v[0]) for k,v in parse_qs(u.query).items())
        try:
            r=int(q.get('r',0)); require(0<=r<5,'Peran tidak valid')
            j=q.get('j','')
            with closing(connect()) as db:
                if u.path=='/':return self.reply(page(db,r,j,q.get('msg','')))
                if u.path=='/csv' and r in (0,1):return self.reply(report(db,q['type'],j),'text/csv; charset=utf-8')
            self.send_error(404)
        except (ValueError,KeyError):self.send_error(400)
    def do_POST(self):
        if self.path!='/event' or self.headers.get('Host')!=HOST or self.headers.get('Origin')!=ROOT:return self.send_error(403)
        try:
            n=int(self.headers.get('Content-Length','0')); require(0<n<=64000,'Ukuran data salah')
            p={k:v[0] for k,v in parse_qs(self.rfile.read(n).decode()).items()}
            if p.pop('token','')!=TOKEN:return self.send_error(403)
            r=int(p['r']);require(0<=r<5,'Peran tidak valid')
            with closing(connect()) as db,db: msg=action(db,r,p)
            self.send_response(303);self.send_header('Location','/?'+urlencode(dict(r=r,j=p['job'],msg=msg)));self.end_headers()
        except (ValueError,KeyError,sqlite3.IntegrityError) as e:
            msg=str(e) if isinstance(e,ValueError) else 'Periksa input, nomor SPK dan kode unik.'
            self.reply('<meta charset="utf-8"><p>'+esc(msg)+'</p>Gunakan tombol Kembali di browser.',code=400)
if __name__=='__main__':
    init()
    print('Buka '+ROOT+'  |  Ctrl+C untuk berhenti',flush=True)
    HTTPServer(('127.0.0.1',8765),Web).serve_forever()

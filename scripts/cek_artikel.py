#!/usr/bin/env python3
"""Gerbang artikel: python3 cek_artikel.py brief.md artikel.(html|md) sampul.jpg
Mencetak LOLOS (kode 0) atau daftar yang gagal (kode 1)."""
import html, os, re, struct, sys

def ukuran(p):
    b = open(p, 'rb').read()
    if b[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', b[16:24])
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
        k = b[12:16]
        if k == b'VP8X':
            return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
        if k == b'VP8 ':
            w, h = struct.unpack('<HH', b[26:30]); return w & 0x3fff, h & 0x3fff
        n = int.from_bytes(b[21:25], 'little'); return (n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1
    i = 2
    while b[:2] == b'\xff\xd8' and i < len(b) - 9:
        if b[i] != 0xff: i += 1; continue
        m = b[i + 1]
        if m == 0xff: i += 1; continue
        if 0xc0 <= m <= 0xcf and m not in (0xc4, 0xc8, 0xcc):
            h, w = struct.unpack('>HH', b[i + 5:i + 9]); return w, h
        i += 2 + struct.unpack('>H', b[i + 2:i + 4])[0]
    raise ValueError('format gambar tidak dikenal')

if len(sys.argv) != 4:
    sys.exit(__doc__)
gagal = []
def cek(ok, pesan):
    if not ok: gagal.append(pesan)
fb, fa, fg = sys.argv[1:]
for f in (fb, fa, fg): cek(os.path.isfile(f), f'berkas tidak ada: {f}')

if os.path.isfile(fb):
    b = open(fb, encoding='utf-8').read()
    def bagian(n):
        m = re.search(r'^#{2,3} ' + n + r'[^\n]*\n(.*?)(?=^#{2,3} |\Z)', b, re.M | re.S | re.I)
        return m.group(1).strip() if m else ''
    for n in ('Search Intent', 'Competitor Analysis', 'Winning Outline', 'Unique Angle', 'Audit', 'Cek fakta', 'Pasang', 'Sumber'):
        cek(bagian(n), f'brief: bagian "{n}" kosong atau tidak ada')
    baris = [r for r in bagian('Competitor Analysis').splitlines() if re.match(r'\|\s*\d', r)]
    cek(len(baris) >= 3, f'brief: pesaing baru {len(baris)}, minimal 3')
    cek(re.search(r'\d+\s*/\s*100', bagian('Audit')), 'brief: Audit belum memuat skor /100')
    cek(re.search(r'https?://', bagian('Sumber')), 'brief: Sumber belum memuat alamat')
    fakta = [[s.strip() for s in r.strip().strip('|').split('|')] for r in bagian('Cek fakta').splitlines() if r.lstrip().startswith('|')]
    fakta = [r for r in fakta if not re.fullmatch(r'[-: ]*', ''.join(r)) and r[-1].lower() != 'status']
    cek(fakta, 'brief: Cek fakta belum memuat baris klaim')
    for r in fakta: cek(r[-1].strip('`*') in ('COCOK', 'DIPERBAIKI', 'DIBUANG'), f'Cek fakta: "{r[0][:50]}" berstatus "{r[-1]}"')
    p = dict((k.lower(), v.strip()) for k, v in re.findall(r'^- (Judul|Deskripsi|Slug|Alt|Jadwal):(.*)$', bagian('Pasang'), re.M | re.I))
    for k in ('judul', 'deskripsi', 'slug', 'alt', 'jadwal'): cek(p.get(k), f'Pasang: "{k}" kosong')
    cek(len(p.get('judul', '')) <= 60, 'judul lebih dari 60 karakter')
    cek(len(p.get('deskripsi', '')) <= 150, 'deskripsi lebih dari 150 karakter')
    cek(80 <= len(p.get('alt', '')) <= 160, f'alt {len(p.get("alt", ""))} karakter, harus 80-160')
    cek(re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', p.get('slug', '')), 'slug harus huruf kecil dan tanda hubung')

if os.path.isfile(fa):
    a = open(fa, encoding='utf-8').read()
    teks = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', a)))
    cek(not re.search('[\u2013\u2014]', teks), 'artikel: masih ada tanda pisah panjang')
    cek(not re.search(r'\[(NEEDS FACT|REAL DATA|TODO)', a), 'artikel: masih ada penanda fakta kosong')
    cek(re.search(r'<h2|^## ', a, re.M), 'artikel: belum ada H2')
    cek(not re.search(r'<h1|^# ', a, re.M), 'artikel: H1 datang dari judul, jangan ditulis di isi')
    cek('application/ld+json' not in a or 'FAQPage' not in a, 'artikel: jangan memakai FAQPage')
    print(f'info: {len(teks.split())} kata, {len(re.findall(r"href=|](?=[(])", a))} tautan')

if os.path.isfile(fg):
    kb = os.path.getsize(fg) / 1024
    cek(kb <= 350, f'sampul {kb:.0f} KB, maksimal 350')
    try:
        w, h = ukuran(fg)
        cek(w >= 1200, f'sampul {w} px, minimal 1200')
        cek(abs(w / h - 16 / 9) < 0.03, f'sampul {w}x{h}, bukan 16:9')
    except Exception as e: cek(False, f'sampul: {e}')

for g in gagal: print('GAGAL:', g)
print('LOLOS' if not gagal else f'{len(gagal)} gagal: artikel masih draf')
sys.exit(bool(gagal))

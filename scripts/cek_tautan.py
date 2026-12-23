#!/usr/bin/env python3
"""Cek tautan artikel: python3 cek_tautan.py artikel.(html|md)
OK, MATI (404, 410, domain hilang) atau PERIKSA (ditolak atau gagal; buka di browser).
Kode 1 kalau ada yang MATI."""
import html, re, socket, ssl, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

def cek(u):
    try:
        r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(r, timeout=20) as f: return 'OK', f.status
    except urllib.error.HTTPError as e:
        return ('MATI' if e.code in (404, 410) else 'PERIKSA'), e.code
    except urllib.error.URLError as e:
        if isinstance(e.reason, ssl.SSLError): return 'PERIKSA', 'sertifikat'
        return ('MATI' if isinstance(e.reason, socket.gaierror) else 'PERIKSA'), e.reason
    except Exception as e: return 'PERIKSA', e

if len(sys.argv) != 2: sys.exit(__doc__)
t = open(sys.argv[1], encoding='utf-8').read()
urls = re.findall(r'href=["\'](https?://[^"\']+)', t) + re.findall(r'\]\((https?://[^)\s]+)', t)
urls = list(dict.fromkeys(html.unescape(u) for u in urls))
with ThreadPoolExecutor(8) as p: hasil = list(p.map(cek, urls))
for u, (s, k) in zip(urls, hasil): print(f'{s:8}{k}  {u}')
if any(k == 'sertifikat' for _, k in hasil): print('info: sertifikat Python belum terpasang; ulangi dengan SSL_CERT_FILE=/etc/ssl/cert.pem')
mati = sum(s == 'MATI' for s, _ in hasil)
print(f'{len(urls)} tautan, {mati} mati')
sys.exit(bool(mati))

#!/usr/bin/env python3
"""Erzeugt die QR-Codes zu den Store-Seiten als SVG (img/qr/). Rechnet alles hier am Rechner (OpenCV) und liest jeden Code zur Kontrolle wieder ein."""
import cv2, numpy as np, pathlib
Z = pathlib.Path(__file__).resolve().parent.parent / 'img' / 'qr'; Z.mkdir(parents=True, exist_ok=True)
A = {'pf': 6837782602, 'sb': 6842813001, 'kw': 6837781263, 'bo': 6837782089, 'go': 6837781772, 'ga': 6837782224}
G = {'pf': 'pferdehof', 'kw': 'kawumm', 'bo': 'boxbert', 'go': 'golemball', 'ga': 'gassenfaeuste'}   # Schlaubergen erst, wenn es bei Google öffentlich ist
def lesen(b):   # mehrere Größen, leicht unscharf wie eine Kamera, zwei Lesegeräte
    o = []
    for f in (5, 8, 11):
        g = cv2.GaussianBlur(cv2.resize(b, None, fx=f, fy=f, interpolation=cv2.INTER_NEAREST), (0, 0), 1.2)
        for d in (cv2.QRCodeDetector(), cv2.QRCodeDetectorAruco()): o.append(d.detectAndDecode(g)[0])
    return o
def machen(name, url):
    pr = cv2.QRCodeEncoder_Params(); pr.correction_level = cv2.QRCODE_ENCODER_CORRECT_LEVEL_M
    q = cv2.QRCodeEncoder_create(pr).encode(url); d = q < 128; ys, xs = np.where(d); d = d[ys.min():ys.max()+1, xs.min():xs.max()+1]; n = d.shape[0]
    assert d.shape[0] == d.shape[1] and (n - 17) % 4 == 0, d.shape
    b = np.pad(np.where(d, 0, 255).astype(np.uint8), 4, constant_values=255); t = lesen(b); assert t.count(url) >= 3 and set(t) <= {url, ''}, (t, url)
    w = ''.join(f'M{x+4} {y+4}h1v1h-1z' for y in range(n) for x in range(n) if d[y, x])
    (Z / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n+8} {n+8}" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h{n+8}v{n+8}H0z"/><path fill="#12325B" d="{w}"/></svg>'); print(name, n, 'gelesen:', t.count(url), 'von', len(t), url)
for k, i in A.items(): machen(k + '-apple', f'https://apps.apple.com/app/id{i}')
for k, i in G.items(): machen(k + '-google', f'https://play.google.com/store/apps/details?id=de.winsauer.{i}')
machen('ausdrucken', 'https://mawisys.github.io/ausdrucken.html')   # für den Aushang (bau/aushang.py)

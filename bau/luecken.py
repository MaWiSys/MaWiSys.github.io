#!/usr/bin/env python3
"""Schließt offene Stellen in den Ausmalbildern, damit jedes Feld einen geschlossenen Rand hat und der Farbeimer nicht ausläuft.
Gilt für die Linienbilder am Bildschirm (img/<sprache>/linie-<name>.webp) und für die Vorlagen der Druck-PDFs (bau/druck/<bild>.png).
Aufruf: python3 bau/luecken.py   zeichnet die Schlusslinien in beide (mehrfach aufrufen schadet nicht). Danach bau/druck.py und bau/einzeln.py für die PDFs.
bau/malbilder.py ruft schliessen() beim Neubauen selbst auf."""
import pathlib
from PIL import Image, ImageDraw
W = pathlib.Path(__file__).resolve().parent.parent; L = ('de', 'en', 'es')
# je Bild: Bögen aus Anfang, Zugpunkt und Ende (in Bildpunkten des Linienbildes), Strichdicke 7
LINIEN = {
    'fernanda-rahmen': [((398, 1436), (432, 1462), (472, 1442)),   # Brust unten: Umriss bis zur Spitze
                        ((541, 1281), (560, 1262), (569, 1229))],  # Brust rechts: Spitze bis zur Mähne
    'hella-rahmen': [((725, 1484), (723, 1496), (722, 1508))],     # Mähnenspitze rechts unten bis zur Blume
    'fernanda-springplatz': [   # Blätter der drei Blumen am Stiel, dann Grundlinien der zehn Grasbüschel
        ((128, 1789), (137, 1784), (147, 1780)), ((170, 1792), (162, 1785), (155, 1778)), ((604, 1784), (593, 1790), (583, 1797)),
        ((635, 1794), (626, 1786), (617, 1779)), ((1051, 1782), (1040, 1786), (1030, 1791)), ((1068, 1792), (1063, 1778), (1058, 1765)),
        ((1096, 782), (1128, 787), (1160, 782)), ((835, 811), (876, 815), (918, 809)), ((34, 1064), (71, 1067), (108, 1061)),
        ((675, 1462), (739, 1466), (804, 1460)), ((33, 1526), (65, 1530), (98, 1525)), ((1090, 1531), (1125, 1536), (1160, 1532)),
        ((353, 1576), (392, 1580), (432, 1574)), ((783, 1595), (828, 1601), (874, 1598)), ((336, 1732), (382, 1732), (428, 1722)),
        ((811, 1756), (849, 1759), (888, 1752))],
    'hella-koppel': [   # Grundlinien der zehn Grasbüschel, dann vier Blätter am Stiel
        ((165, 1776), (154, 1769), (143, 1762)), ((581, 1792), (588, 1783), (596, 1775)), ((634, 1788), (621, 1786), (609, 1785)),
        ((1075, 1782), (1068, 1770), (1061, 1759)), ((52, 926), (98, 931), (145, 926)), ((609, 1385), (751, 1393), (893, 1391)),
        ((106, 1391), (198, 1395), (290, 1389)), ((1080, 1476), (1119, 1474), (1159, 1463)), ((504, 1455), (552, 1465), (601, 1465)),
        ((45, 1472), (86, 1481), (127, 1480)), ((767, 1542), (819, 1538), (872, 1524)), ((334, 1520), (381, 1523), (428, 1517)),
        ((332, 1755), (375, 1749), (418, 1734)), ((809, 1770), (848, 1775), (888, 1771))],
    'hella-hof': [   # Grundlinien der acht Grasbüschel
        ((778, 761), (798, 764), (818, 757)), ((1109, 858), (1128, 867), (1148, 866)), ((52, 1050), (88, 1058), (124, 1057)),
        ((124, 1308), (171, 1309), (219, 1301)), ((635, 1407), (674, 1411), (713, 1405)), ((64, 1487), (102, 1489), (141, 1482)),
        ((334, 1698), (385, 1706), (436, 1704)), ((772, 1702), (820, 1706), (868, 1700))],
    'wasti-naschstand': [   # Grundlinien der zwei Grasbüschel
        ((1079, 1224), (1129, 1228), (1179, 1222)), ((32, 1240), (83, 1243), (135, 1237))],
}
DICK, FEIN = 7, 4
# Vorlage der Druck-PDFs je Bild (1638 x 2457, das Linienbild ist dasselbe Bild in 1200 x 1800)
VORLAGE = {'hella-hof': 'hella_1', 'hella-koppel': 'hella_2', 'hella-rahmen': 'hella_3', 'fernanda-box': 'fernanda_1', 'fernanda-springplatz': 'fernanda_2', 'fernanda-rahmen': 'fernanda_3',
           'ida-backstube': 'ida_1', 'ida-teig': 'ida_2', 'wasti-naschstand': 'wasti_1', 'wasti-sparen': 'wasti_2'}

def maske(groesse, name, mass=1.0):
    """Die Schlusslinien als Graubild (weiß = Linie); mass rechnet vom Linienbild auf eine größere Vorlage um."""
    gross = Image.new('L', (groesse[0] * FEIN, groesse[1] * FEIN), 0); z = ImageDraw.Draw(gross); f = FEIN * mass; d = DICK * f
    for a, m, e in LINIEN[name]:
        pkt = [(((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * m[0] + t * t * e[0]) * f, ((1 - t) ** 2 * a[1] + 2 * (1 - t) * t * m[1] + t * t * e[1]) * f) for t in (k / 40 for k in range(41))]
        z.line(pkt, fill=255, width=round(d), joint='curve')
        for x, y in (pkt[0], pkt[-1]): z.ellipse([x - d / 2, y - d / 2, x + d / 2, y + d / 2], fill=255)
    return gross.resize(groesse, Image.LANCZOS)

def schliessen(bild, name):
    """Gibt das Linienbild mit den Schlusslinien zurück (unverändert, wenn für das Bild keine hinterlegt sind)."""
    if name not in LINIEN: return bild
    neu = bild.convert('RGBA'); neu.paste(Image.new('RGBA', bild.size, (17, 17, 17, 255)), mask=maske(bild.size, name))
    return neu

def vorlage(name):
    """Zeichnet die Schlusslinien in die Vorlage der Druck-PDFs (schwarz auf weiß)."""
    d = W / f'bau/druck/{VORLAGE[name]}.png'; b = Image.open(d).convert('L')
    b.paste(17, mask=maske(b.size, name, b.width / 1200)); b.save(d, optimize=True); return d

if __name__ == '__main__':
    for l in L:
        for n in LINIEN:
            d = W / f'img/{l}/linie-{n}.webp'; schliessen(Image.open(d), n).save(d, lossless=True, method=6); print(l, n, d.stat().st_size // 1024, 'KB')
    for n in LINIEN:
        d = vorlage(n); print('Druck', n, d.stat().st_size // 1024, 'KB')

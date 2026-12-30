#!/usr/bin/env python3
"""Druckvorlagen im Download-Bereich von GitHub.
python3 bau/downloads.py        zeigt, wie oft jede Datei geladen wurde
python3 bau/downloads.py hoch   lädt fehlende PDFs aus druck/ hoch (Name: <vorlage>-<sprache>.pdf)
Achtung: Wird eine Datei ersetzt, beginnt ihre Zählung wieder bei null. Vorher die Zahlen notieren."""
import json, pathlib, subprocess, sys
W = pathlib.Path(__file__).resolve().parent.parent; R = 'repos/MaWiSys/mawisys.github.io/releases'; MARKE = 'druckvorlagen'
def gh(*a): return json.loads(subprocess.run(['gh', 'api', *a], check=True, capture_output=True, text=True).stdout)
r = next((x for x in gh(R) if x['tag_name'] == MARKE), None)
if 'hoch' in sys.argv:
    r = r or gh(R, '-f', 'tag_name=' + MARKE, '-f', 'target_commitish=main', '-f', 'name=Druckvorlagen', '-f', 'body=Kostenlose Vorlagen zum Ausdrucken von https://mawisys.github.io/ausdrucken.html')
    da = {a['name'] for a in r['assets']}
    for f in sorted((W / 'druck').glob('*/*.pdf')):
        n = f'{f.stem}-{f.parent.name}.pdf'
        if n not in da: gh('-X', 'POST', '-H', 'Content-Type: application/pdf', f"https://uploads.github.com/{R}/{r['id']}/assets?name={n}", '--input', str(f)); print('hochgeladen:', n)
    r = next(x for x in gh(R) if x['tag_name'] == MARKE)
if not r: sys.exit('Der Download-Bereich ist noch nicht angelegt.')
for a in sorted(r['assets'], key=lambda a: -a['download_count']): print(f"{a['download_count']:6}  {a['name']}")
print(f"{sum(a['download_count'] for a in r['assets']):6}  zusammen")

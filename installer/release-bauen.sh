#!/usr/bin/env bash
# Baut JSLab-Windows.zip (portabel, für das Auto-Update) und JSLab-Setup.exe samt .sha256.
# Aufruf aus dem Projektordner:  installer/release-bauen.sh <Ausgabeordner>
# Benötigt: .NET 10 SDK (App wird self-contained gebaut, Nutzer brauchen keine Runtime), NSIS (makensis), python3, unzip, curl.
# Das mitgelieferte Node.js (Ordner node) baut werkzeuge/node-einbetten.sh.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$(mkdir -p "${1:-$ROOT/release}" && cd "${1:-$ROOT/release}" && pwd)"
VERSION="$(sed -n 's:.*<Version>\(.*\)</Version>.*:\1:p' "$ROOT/src/JSLab/JSLab.csproj")"
PUB="$OUT/publish"; rm -rf "$PUB"
[ -f "$ROOT/node-laufzeit/node.exe" ] || bash "$ROOT/werkzeuge/node-einbetten.sh" "$ROOT/downloads"
dotnet publish "$ROOT/src/JSLab/JSLab.csproj" -c Release -r win-x64 --self-contained true \
  -p:PublishSingleFile=true -p:EnableCompressionInSingleFile=true -p:EnableWindowsTargeting=true -o "$PUB"
rm -f "$PUB"/*.pdb
cp "$ROOT/installer/LIESMICH-App.txt" "$PUB/LIESMICH.txt"
cp "$ROOT/LICENSE" "$ROOT/THIRD-PARTY-NOTICES.txt" "$PUB/"
python3 - "$PUB" "$OUT" <<'PY'
import sys, zipfile, os
pub, out = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(os.path.join(out, 'JSLab-Windows.zip'), 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for f in ['JSLab.exe', 'LIESMICH.txt', 'LICENSE', 'THIRD-PARTY-NOTICES.txt']:
        z.write(os.path.join(pub, f), 'JSLab/' + f)
    for wurzel, _, dateien in os.walk(os.path.join(pub, 'node')):
        for f in sorted(dateien):
            pfad = os.path.join(wurzel, f)
            z.write(pfad, 'JSLab/' + os.path.relpath(pfad, pub).replace(os.sep, '/'))
lic = open(os.path.join(pub, 'LICENSE'), encoding='utf-8').read().replace('\r\n', '\n').replace('\n', '\r\n')
open(os.path.join(pub, 'LICENSE-crlf.txt'), 'w', encoding='utf-8', newline='').write(lic)
PY
cp "$ROOT/src/JSLab/Ressourcen/app.ico" "$PUB/"
makensis -WX -V2 -DVERSION="$VERSION" -DSRC="$PUB" -DOUT="$OUT/JSLab-Setup.exe" "$ROOT/installer/JSLab.nsi"
cd "$OUT"
for f in JSLab-Windows.zip JSLab-Setup.exe; do sha256sum "$f" > "$f.sha256"; done
cat ./*.sha256

#!/usr/bin/env bash
# Baut den Ordner node-laufzeit/ (beim Build als „node“ neben JSLab.exe):
#   1. offizielles Node.js-Windows-Zip (64-bit) entpacken, SHA-256 von nodejs.org geprüft
#   2. TypeScript 5.9.3 daneben nach node_modules/typescript legen, SHA-1 der npm-Registry geprüft
# Aufruf: werkzeuge/node-einbetten.sh [ordner-mit-downloads]
set -euo pipefail
cd "$(dirname "$0")/.."

NODE_VERSION=24.18.0
NODE_ZIP=node-v${NODE_VERSION}-win-x64.zip
# https://nodejs.org/dist/v24.18.0/SHASUMS256.txt
NODE_SHA256=0ae68406b42d7725661da979b1403ec9926da205c6770827f33aac9d8f26e821
TS_VERSION=5.9.3
TS_TGZ=typescript-${TS_VERSION}.tgz
# npm view typescript@5.9.3 dist.shasum
TS_SHA1=5b4f59e15310ab17a216f5d6cf53ee476ede670f
QUELLE="${1:-downloads}"
ZIEL=node-laufzeit

mkdir -p "$QUELLE/npm"
if [ ! -f "$QUELLE/$NODE_ZIP" ]; then
  curl -fL -o "$QUELLE/$NODE_ZIP" "https://nodejs.org/dist/v${NODE_VERSION}/${NODE_ZIP}"
fi
echo "$NODE_SHA256  $QUELLE/$NODE_ZIP" | sha256sum -c -
if [ ! -f "$QUELLE/npm/$TS_TGZ" ]; then
  curl -fL -o "$QUELLE/npm/$TS_TGZ" "https://registry.npmjs.org/typescript/-/typescript-${TS_VERSION}.tgz"
fi
echo "$TS_SHA1  $QUELLE/npm/$TS_TGZ" | sha1sum -c -

rm -rf "$ZIEL"
mkdir -p "$ZIEL"
tmpdir=$(mktemp -d)
if command -v unzip >/dev/null 2>&1; then
  unzip -q "$QUELLE/$NODE_ZIP" -d "$tmpdir"
else
  py=""
  for kandidat in python python3; do
    if "$kandidat" -c "import zipfile" >/dev/null 2>&1; then py=$kandidat; break; fi
  done
  if [ -z "$py" ]; then
    echo "Zum Entpacken fehlt unzip oder ein echtes Python." >&2
    exit 1
  fi
  "$py" - "$QUELLE/$NODE_ZIP" "$tmpdir" <<'PY'
import sys, zipfile
zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])
PY
fi
mv "$tmpdir"/node-v${NODE_VERSION}-win-x64/* "$ZIEL/"
rm -rf "$tmpdir"

tsdir=$(mktemp -d)
tar -xzf "$QUELLE/npm/$TS_TGZ" -C "$tsdir"
rm -rf "$ZIEL/node_modules/typescript"
mkdir -p "$ZIEL/node_modules"
mv "$tsdir/package" "$ZIEL/node_modules/typescript"
rm -rf "$tsdir"

test -f "$ZIEL/node.exe"
test -f "$ZIEL/node_modules/typescript/package.json"
echo "Fertig: $ZIEL ($(du -sh "$ZIEL" | cut -f1)), Node $NODE_VERSION, TypeScript $TS_VERSION"

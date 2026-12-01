#!/bin/zsh
# Régénère l'icône : icon.png et icon.icns à partir de make_icon.swift et motif.png.
set -euo pipefail
cd "$(dirname "$0")"
T="$(mktemp -d)"; mkdir "$T/icon.iconset"
swift make_icon.swift icon.png
for s in 16 32 128 256 512; do
  sips -z $s $s icon.png --out "$T/icon.iconset/icon_${s}x${s}.png" >/dev/null
  sips -z $((s*2)) $((s*2)) icon.png --out "$T/icon.iconset/icon_${s}x${s}@2x.png" >/dev/null
done
iconutil -c icns "$T/icon.iconset" -o icon.icns
echo "OK : assets/icon.png, assets/icon.icns"

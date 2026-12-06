#!/bin/sh
# Installe tout ce qu'il faut dans un espace de travail neuf (≈ 2 min).
set -e
pip install --break-system-packages -q pycairo numpy scipy pillow piper-tts fonttools 2>&1 | grep -v -i warning || true
mkdir -p ~/voices && cd ~/voices
for m in fr_FR-siwis-medium fr_FR-tom-medium; do
  [ -d vits-piper-$m ] || (curl -sSL -m 300 -o $m.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-$m.tar.bz2 && tar xjf $m.tar.bz2 && rm $m.tar.bz2)
done
mkdir -p ~/.fonts ~/fontsrc && cd ~/fontsrc
[ -f ~/.fonts/Fredoka-SemiBold.ttf ] || (curl -sSL -m 60 -o Fredoka.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/fredoka/Fredoka%5Bwdth,wght%5D.ttf" && fonttools varLib.instancer Fredoka.ttf wght=600 wdth=100 --update-name-table -q -o ~/.fonts/Fredoka-SemiBold.ttf)
[ -f ~/.fonts/Nunito-Black.ttf ] || (curl -sSL -m 60 -o Nunito.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/nunito/Nunito%5Bwght%5D.ttf" && fonttools varLib.instancer Nunito.ttf wght=900 --update-name-table -q -o ~/.fonts/Nunito-Black.ttf)
fc-cache -f >/dev/null
fc-list : family | grep -E "^(Fredoka|Nunito)" | sort -u
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband && echo "ffmpeg rubberband ok"
echo "setup ok"

#!/usr/bin/env bash
# Builds the portable Windows folder and zip of ClipKit, from Linux or macOS (nothing here runs Windows code).
# Needs: python3 with pip, curl, unzip, tar, zip.   Usage: portable/build.sh [output folder]
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$(realpath -m "${1:-$HERE/dist}")"
DL="$OUT/downloads"; X="$OUT/extract"; R="$OUT/ClipKit"
PY_VER=3.11.9
MODEL=sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8
mkdir -p "$DL"; rm -rf "$X" "$R"; mkdir -p "$X"/{py,ff,deno,model} "$R"/{bin,app,data/models}

get() { [ -s "$DL/$1" ] || curl -fL --retry 3 -o "$DL/$1" "$2"; }
get python.nupkg "https://api.nuget.org/v3-flatcontainer/python/$PY_VER/python.$PY_VER.nupkg"    # the official CPython build for Windows
get ffmpeg.zip   "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl-shared.zip"
get deno.zip     "https://github.com/denoland/deno/releases/latest/download/deno-x86_64-pc-windows-msvc.zip"   # yt-dlp needs it for YouTube
get model.tar.bz2 "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$MODEL.tar.bz2"

(cd "$X/py" && unzip -q "$DL/python.nupkg") && cp -r "$X/py/tools" "$R/python"
(cd "$X/ff" && unzip -q "$DL/ffmpeg.zip") && cp "$X"/ff/*/bin/{ffmpeg.exe,ffprobe.exe} "$X"/ff/*/bin/*.dll "$R/bin/" && cp "$X"/ff/*/LICENSE.txt "$R/bin/FFMPEG-LICENSE.txt"
(cd "$X/deno" && unzip -q "$DL/deno.zip") && cp "$X/deno/deno.exe" "$R/bin/"
tar -xjf "$DL/model.tar.bz2" -C "$X/model" && rm -rf "$X/model/$MODEL/test_wavs" && mv "$X/model/$MODEL" "$R/data/models/"

python3 -m pip install -q --target "$R/python/Lib/site-packages" --platform win_amd64 --python-version 3.11 \
  --implementation cp --abi cp311 --only-binary=:all: -r "$HERE/requirements.txt"
rm -rf "$R/python/Lib/site-packages/"{bin,Scripts} "$R"/python/Lib/site-packages/*.whl
# the Microsoft C++ runtime next to python.exe, so the speech and video libraries load on a PC that never installed it
python3 -m pip download -q msvc-runtime --platform win_amd64 --python-version 3.11 --only-binary=:all: -d "$X/msvc"
(cd "$X/msvc" && unzip -qo ./*.whl) && cp -n "$X"/msvc/*.data/data/*.dll "$R/python/"

(cd "$HERE" && git archive HEAD studio web requirements.txt LICENSE TRADEMARKS.md | tar -x -C "$R/app")
cp "$HERE/portable/"{"Start ClipKit.bat","Stop ClipKit.bat",README.txt,portable.txt} "$R/"

rm -f "$OUT/ClipKit-windows.zip"
(cd "$OUT" && zip -qr -9 ClipKit-windows.zip ClipKit)
rm -rf "$X"
ls -la "$OUT/ClipKit-windows.zip"

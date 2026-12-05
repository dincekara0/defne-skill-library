#!/bin/bash
# LibreDWG kurulum - 45 sn'lik bash zaman asimlarina dayanikli, tekrar cagrilabilir.
# TAMAM yazana kadar tekrar calistir.
set -u
VER=0.13.3
DIR=$HOME/libredwg-$VER

if [ -x "$DIR/programs/dwgread" ]; then echo "TAMAM: $DIR/programs/dwgread hazir"; exit 0; fi

if [ ! -d "$DIR" ]; then
  echo "[1/3] Kaynak indiriliyor..."
  cd $HOME && curl -sL -o libredwg.tar.gz \
    https://github.com/LibreDWG/libredwg/releases/download/$VER/libredwg-$VER.tar.gz \
    && tar xzf libredwg.tar.gz || { echo "HATA: indirme/acma basarisiz"; exit 1; }
fi
cd "$DIR"

if [ ! -f config.status ]; then
  echo "[2/3] configure (40 sn siniri ile, -C onbellekli)..."
  timeout 40 ./configure -C --disable-bindings --prefix=$HOME/.local > configure.log 2>&1
  [ -f config.status ] || { echo "DEVAM: configure bitmedi, scripti tekrar calistir"; exit 2; }
fi

echo "[3/3] make (-O0, -j2, 40 sn dilimleri)..."
timeout 40 make -j2 CFLAGS="-O0" > make.log 2>&1
if [ -x programs/dwgread ]; then echo "TAMAM: $DIR/programs/dwgread hazir"; exit 0; fi
echo "DEVAM: derleme suruyor ($(ls src/*.lo 2>/dev/null | wc -l) modul bitti), scripti tekrar calistir"
exit 2

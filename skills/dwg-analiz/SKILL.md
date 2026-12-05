---
name: dwg-analiz
description: >-
  Her turden AutoCAD DWG dosyasini acik kaynak LibreDWG ile JSON'a cevirip okur ve
  analiz eder: katmanlar, bloklar, metin etiketleri, olculer, geometri ve plan
  gorsellestirme. Mimari, statik, mekanik, elektrik, harita, altyapi; disiplin
  farketmez. Su taleplerde tetiklenir: "DWG oku", "DWG analiz et", "AutoCAD dosyasini
  incele", "cizimi ac", "cizimden olcu/metin/katman cikar", "kat planini oku",
  "DWG'yi gorsellestir", "DWG'den rapor/tablo cikar", "DWG iceriginde ara".
  Kullanici .dwg uzantili dosya yukledigi her durumda kullan. Kabuk erisimi ve
  derleyici gerektirir (Cowork/Claude Code); claude.ai web sohbetinde calismaz.
---

# DWG Analiz

DWG kapali bir ikili formattir; dogrudan okunamaz. Bu skill LibreDWG'yi derleyip
DWG -> JSON cevirisi yapar, sonra JSON'dan yapilandirilmis veri cikarir.
Analizin amacini (olcu kontrolu, metraj, envanter, karsilastirma, yonetmelik
uygunlugu, vb.) kullanici belirler; skill veri katmanini saglar.

## Is akisi

### 1. Ortam kontrolu
```bash
ls $HOME/.local/bin/dwgread 2>/dev/null || ls $HOME/libredwg-*/programs/dwgread 2>/dev/null
```
Yoksa kurulum scriptini calistir (asagida). Binary $HOME altinda kaldigi surece
sonraki oturumlarda yeniden derleme gerekmez.

### 2. LibreDWG kurulumu (yoksa)
`scripts/setup_libredwg.sh` calistir. ONEMLI derleme notlari:
- Sandbox bash cagrilarinin ~45 sn zaman asimi vardir. Script `timeout 40 make`
  donguleriyle calisir; make kaldigi yerden devam eder. "TAMAM" gorene kadar
  scripti TEKRAR TEKRAR cagir (tipik 3-6 cagri).
- Buyuk C dosyalari icin CFLAGS="-O0" kullanilir; paralellik -j2 (OOM koruma).
- apt/root genelde yoktur; kaynaktan derleme varsayilan yoldur.

### 3. DWG -> JSON
```bash
DWGREAD=$(ls $HOME/.local/bin/dwgread $HOME/libredwg-*/programs/dwgread 2>/dev/null | head -1)
$DWGREAD -O json -o /tmp/cizim.json <dosya.dwg>
```
JSON buyuk olur (10 MB DWG -> ~350 MB JSON). Dogrudan okumaya calisma;
her zaman akisli (satir satir) ayristir.

### 4. Veri cikarma
```bash
python3 scripts/parse_dwg_json.py /tmp/cizim.json /tmp/dwgout
```
Cikti:
- `labels.txt`: tum metin etiketleri, koordinat + temizlenmis icerik. ILK BUNA BAK:
  cizimin ne anlattigini (basliklar, mahal/parca adlari, olcu degerleri, notlar,
  antet) en hizli bu dosya soyler. grep ile ara.
- `model.pkl`: entities (LINE/LWPOLYLINE/ARC/CIRCLE/TEXT/MTEXT/INSERT/DIMENSION...),
  katman haritasi, blok haritasi. Python ile sorgulanir.
- `ozet.txt`: nesne sayilari, katman listesi, modelspace bilgisi.

### 5. Gorsellestirme
```bash
python3 scripts/render_views.py /tmp/dwgout <x0> <x1> <y0> <y1> /tmp/gorunum.png
```
Once genis pencereyle genel bakis render et, Read ile goruntule, pafta duzenini
tespit et; sonra ilgili bolgeleri dar pencereyle buyut. Baslik etiketleri
(labels.txt icindeki koordinatlariyla) gorunum pencerelerini verir.

### 6. Analiz
Kullanicinin sorusuna gore labels.txt + model.pkl uzerinde calis.
Olcum tarifleri ve yontem notlari icin `reference/analiz-tarifleri.md` dosyasini oku.

## Kritik teknik notlar (yasanmis sorunlar)
- `dwg2dxf` ciktisinda katman ve blok adlari kaybolabiliyor; HER ZAMAN
  `dwgread -O json` kullan.
- Metinlerde karisik kodlama olur: once UTF-8, hata veren satirda cp1254 (Turkce)
  fallback. `\U+XXXX` kacislarini cozumle.
- Modelspace entiteleri `entmode == 2` ile bulunur; ownerhandle guvenilmez.
- Icerik cogunlukla bloklarin icindedir: INSERT'leri `block_header` handle ile
  cozumleyip donusum (ins_pt, scale, rotation-radyan) uygulayarak duzlestir.
- Birim kontrolu: $INSUNITS header degeri her zaman guvenilir degil; bilinen bir
  olcu etiketini geometriyle karsilastirarak birimi dogrula (cm/mm/m).

## Kaynak disiplini (zorunlu)
- Rapora giren her sayinin kaynagi bir etiket (koordinatiyla) veya geometrik
  olcum (yontemiyle) olmali. Etiket muellifin beyanidir, olcum degildir; ayri belirt.
- Bulunamayan veriyi tahmin etme; "dogrulanamadi" olarak isaretle.
- Donusum kayipli olabilir; okunan nesne sayisini raporla ve sinirlamayi belirt.

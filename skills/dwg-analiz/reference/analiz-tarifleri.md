# DWG Analiz Tarifleri (disiplinden bagimsiz)

## Pafta duzenini cozme
1. labels.txt icinde baslik kaliplarini ara: "PLANI", "KESIT", "GORUNUS",
   "DETAY", "VAZIYET", olcek yazilari ("1/50", "1/100", "O:1/200").
2. Baslik koordinatlari gorunumlerin cerceve/anchor noktalaridir; her basligin
   ustunde/yaninda kalan pencereyi render edip Read ile dogrula.
3. Ayni icerigin birden fazla kopyasi olabilir (blok kopyalari); calisilacak
   tek referans gorunumu sec ve raporda hangisi oldugunu belirt.

## Etiketlerden yapilandirilmis veri
- Alan etiketleri: "AD | 99.99 m2" kalibi -> mahal/parca envanteri ve alan tablosu.
- Kot etiketleri: "+4.35", "-2.40(-1.KAT)" -> kat/duzey listesi; farklar dusey olculeri verir.
- Olcu zincirleri: salt sayisal MTEXT'ler dimension bloklarina aittir; konumuyla
  birlikte kullan, hangi nesneyi olctugunu dogrulamadan sayiyi kullanma.
- Antet: en sagdaki/alt bant bolgesinde proje adi, muellif, tarih, revizyon, olcek.

## Geometrik olcum tarifleri
- Uzunluk: LINE p1-p2 arasi; LWPOLYLINE ardisik nokta toplami.
- Tekrarlanan paralel cizgiler (merdiven basamagi, izgara, kiris araligi):
  cizgi uzunlugu = eleman genisligi; orta noktalari dik eksene izdusurup
  siralayinca ardisik farklar = adim/aralik. Iki grup ic ice cikarsa (orn. iki
  merdiven kolu) farklar iki degerin toplamina ayrisir; ham koordinatla dogrula.
- Dusey boyutlar (riht, kat yuksekligi) plandan olculemez; adet x birim = duzey
  farki aritmetigiyle kot etiketlerinden capraz dogrula.
- Kapi/pencere: "90/220", "P:160/215" gibi etiketler genislik/yukseklik beyanidir;
  gecis bosluklarinin geometrisiyle tutarliligini orneklem alarak kontrol et.

## Dogrulama asamasi (rapordan once)
1. Ayni degeri iki bagimsiz yoldan uret (etiket vs geometri; etiket vs aritmetik).
2. Tekrar tutarliligi: tek cizgiden degil, ayni degeri veren N nesneden olc.
3. Birim tutarliligi: bilinen bir etiketi (orn. 100'luk kapi) geometriyle karsilastir.
4. Uymayan degerleri silme; "uyusmadi" olarak raporla ve olasi nedeni yaz.

## Cikti onerileri
- Envanter/metraj istenirse: mahal-alan tablosu (XLSX'e uygun).
- Karsilastirma istenirse: etiket koordinatlariyla kaynakli tablo.
- Gorsel kanit: ilgili pencere render + buyutme kirpimi; mesafe/olcu etiketleri
  render scriptinde otomatik mavi vurgulanir.

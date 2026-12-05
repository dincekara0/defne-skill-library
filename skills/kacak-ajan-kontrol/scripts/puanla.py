#!/usr/bin/env python3
"""Kaçak ajan risk puanı.

Kullanım:
  python3 puanla.py bulgular.json [--onceki onceki_puanlar.json] [--cikti puanlar.json]

Puan bir hüküm değildir: bayrak ağırlıklarının mekanik toplamıdır.
Ağırlıklar references/puanlama.md tablosuyla aynı olmalı.
"""
import argparse
import json
import sys

AGIRLIK = {
    "K1": 25, "K2": 20, "K3": 20, "K4": 20, "K5": 20,
    "Y1": 15, "Y2": 5, "Y3": 10, "Y4": 10, "Y5": 5,
    "O1": 10, "O2": 5, "O3": 5, "O4": 5, "O5": 15,
}
PASIF_CARPAN = 0.5
UST_SINIR = 100


def bant(puan):
    if puan >= 60:
        return "Kritik"
    if puan >= 35:
        return "Yüksek"
    if puan >= 15:
        return "Orta"
    return "Düşük"


def hesapla(ajan):
    kodlar = []
    for b in ajan.get("bayraklar", []):
        kod = b.get("kod")
        if kod not in AGIRLIK:
            sys.exit(f"Bilinmeyen bayrak kodu: {kod!r} (ajan: {ajan.get('ad')}). "
                     "Kodu puanlama.md tablosuna ve bu betiğe birlikte ekleyin.")
        if kod not in kodlar:
            kodlar.append(kod)
    ham = sum(AGIRLIK[k] for k in kodlar)
    aktif = ajan.get("aktif", True)
    puan = ham if aktif else ham * PASIF_CARPAN
    puan = int(round(min(puan, UST_SINIR)))
    return kodlar, ham, puan


def main():
    p = argparse.ArgumentParser()
    p.add_argument("bulgular")
    p.add_argument("--onceki")
    p.add_argument("--cikti", default="puanlar.json")
    a = p.parse_args()

    with open(a.bulgular, encoding="utf-8") as f:
        veri = json.load(f)

    onceki = {}
    if a.onceki:
        try:
            with open(a.onceki, encoding="utf-8") as f:
                ham = json.load(f)
                # Hem puanla.py çıktısı ({"satirlar": [...]}) hem panodaki
                # denetim.json (satır listesi) kabul edilir.
                satirlar = ham if isinstance(ham, list) else ham.get("satirlar", [])
                for s in satirlar:
                    s.setdefault("ad", s.get("ajan", s.get("id")))
                    onceki[s["id"]] = s
        except FileNotFoundError:
            print(f"Uyarı: önceki dosya bulunamadı ({a.onceki}); değişim hesaplanmadı.",
                  file=sys.stderr)

    satirlar = []
    for ajan in veri.get("ajanlar", []):
        kodlar, ham, puan = hesapla(ajan)
        eski = onceki.get(ajan["id"])
        if not a.onceki:
            degisim = "İlk tarama"
        elif eski is None:
            degisim = "Yeni"
        else:
            fark = puan - eski["puan"]
            degisim = "Aynı" if fark == 0 else f"{fark:+d}"
        satirlar.append({
            "id": ajan["id"], "ad": ajan["ad"], "tur": ajan.get("tur", ""),
            "aktif": ajan.get("aktif", True), "bayraklar": kodlar,
            "ham_puan": ham, "puan": puan, "oncelik": bant(puan), "degisim": degisim,
        })

    kaldirilan = []
    if a.onceki:
        simdiki = {s["id"] for s in satirlar}
        kaldirilan = [{"id": i, "ad": s["ad"]} for i, s in onceki.items() if i not in simdiki]

    satirlar.sort(key=lambda s: (-s["puan"], s["ad"]))
    ozet = {b: sum(1 for s in satirlar if s["oncelik"] == b)
            for b in ("Kritik", "Yüksek", "Orta", "Düşük")}
    cikti = {
        "tarama_tarihi": veri.get("tarama_tarihi"),
        "not": "Puan, bayrakların mekanik toplamıdır; karar değildir.",
        "ozet": ozet,
        "satirlar": satirlar,
        "kaldirilan": kaldirilan,
    }
    with open(a.cikti, "w", encoding="utf-8") as f:
        json.dump(cikti, f, ensure_ascii=False, indent=2)

    print(f"{len(satirlar)} ajan puanlandı. " +
          ", ".join(f"{k}: {v}" for k, v in ozet.items()))
    for s in satirlar:
        durum = "aktif" if s["aktif"] else "pasif"
        print(f"{s['puan']:>3}  {s['oncelik']:<7} {s['degisim']:<10} {s['ad']} ({durum}) "
              f"[{', '.join(s['bayraklar']) or '-'}]")
    if kaldirilan:
        print("Kaldırılan: " + ", ".join(k["ad"] for k in kaldirilan))


if __name__ == "__main__":
    main()

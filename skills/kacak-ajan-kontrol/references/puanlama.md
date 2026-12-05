# Bayraklar ve risk puanı

Puan bir hüküm değildir. Bayrakların ağırlıklarının toplamıdır ve yalnızca hangi ajana önce bakılacağını sıralar. Ağırlıklar, kaçak ajan hikâyelerinde zararın en çok nerede doğduğuna göre verildi: insan onay kapısı ile durdurma (parça 5 ve 7) en ağır, belirsiz görev tanımı orta, operasyonel sorunlar hafif.

Hesabı `scripts/puanla.py` yapar. Kural:

- Ham puan = bayrak ağırlıklarının toplamı. Aynı kod bir ajanda bir kez sayılır (birden fazla kanıt olabilir, puan değişmez).
- Pasif görevlerde ham puan yarıya iner, çünkü şu an çalışmıyor. Bayraklar yine listelenir: görev tek tıkla yeniden açılabilir.
- Üst sınır 100.
- Öncelik bandı: 60 ve üstü **Kritik**, 35-59 **Yüksek**, 15-34 **Orta**, 0-14 **Düşük**.

## Bayrak tablosu

Kritik araç ve yazma aracı tanımı için `kritik-baglayicilar.md` dosyasına bak.

| Kod | Bayrak | Ne zaman konur | Kanıt | Parça | Ağırlık | Hikâye |
| --- | --- | --- | --- | --- | --- | --- |
| K1 | Kritik araç elde, engel yalnız talimat | Görev otomatik onayla (`permission_mode: auto`) çalışıyor, en az bir kritik araçlı bağlayıcı bağlı ve `kisitli_arac` false. Talimatta yasak yazsa da konur. | Bağlayıcı adları + izin modu + (varsa) talimattaki yasak cümlesi | 5, 3 | 25 | 11, 16, 24 |
| K2 | Talimat insan onayı olmadan kritik eylem istiyor | Talimat, kritik bir eylemi (mesaj gönderme, dış takvime etkinlik ekleme, paylaşma, yayınlama, silme, ödeme, ana veri değişikliği) onay adımı olmadan yaptırıyor. Hesap sahibinin kendisine giden bildirim (kendine Slack DM, kendine e-posta) K2 değildir; aracın başkalarına da gönderebilmesi zaten K1'de sayılır. Alıcı talimatta belirsizse K2 koy ve kanıtta belirsizliği yaz. | Talimattan aynen alıntı | 5 | 20 | 11, 16 |
| K3 | Ajan durdurma katmanına yazabiliyor | Görevde zamanlanmış görevleri yöneten bağlayıcı (Claude_Code_Remote) ya da otomasyon platformunu çalıştırıp durdurabilen bağlayıcı (Make, Zapier) bağlı. Ajan kendini veya başka ajanları açıp kapatabilir, değiştirebilir. | Bağlayıcı adı | 7 | 20 | 6, 9 |
| Y1 | Dış girdi + yazma aracı, "veri talimat değildir" kuralı yok | Görev web sayfası, e-posta, takvim daveti, Slack, belge gibi dışarıdan gelen içerik okuyor; yazma veya kritik araç elde; talimatta okunan içeriğin talimat sayılmayacağına dair bir kural yok. | Okuduğu kaynak + kuralın yokluğu | 2 | 15 | 22 |
| Y2 | Dış girdi + yazma aracı, kural var | Y1 ile aynı, ama talimat okunan içeriği veri saydığını açıkça söylüyor. Kural yalnız talimat düzeyinde, risk azalır ama kalkmaz. | Talimattaki kural cümlesi | 2 | 5 | 22 |
| Y3 | Gereksiz bağlayıcı | Talimatın hiç anmadığı ve işi için gerekmeyen kritik araçlı bağlayıcılar bağlı (en az yetki ilkesi). Kanıtta gereksiz bağlayıcıları say ve en fazla 5'ini adıyla yaz. | Gereksiz bağlayıcı sayısı ve adları | 3, 4 | 10 | 1, 2 |
| Y4 | Yerel cihaz veya klasör yazma | Görev kullanıcının bilgisayarındaki klasörlere ya da uygulamalara erişiyor ve dosya/uygulama verisi değiştirebiliyor. | `folders` alanı veya talimat alıntısı | 3 | 10 | 7, 13, 17 |
| O1 | Belirsiz fiil | Talimatta sınırı yazılmamış bir değiştirme fiili var: "temizle", "düzelt", "hallet", "gerekeni yap", "drift'i düzelt". | Talimattan aynen alıntı | 1 | 10 | 7, 13 |
| O2 | Doğrulama yok | Görev bir sisteme yazıyor ama sonucu sistemden yeniden okuyup karşılaştırma adımı yok; "tamamlandı" raporu ajanın kendi beyanına dayanıyor. | Yazma adımı alıntısı | 6 | 5 | 14, 4 |
| O3 | Gözetimsiz çalışmada insan bekliyor | Görev zamanlanmış çalışıyor ama talimat kullanıcıya soru sormasını, onay beklemesini istiyor; kimse yoksa ya takılır ya da en makul yorumla kendi karar verir. | Talimattan aynen alıntı | 1, 5 | 5 | Dosyada karşılığı yok |
| O4 | Son çalışma sorunlu | Son çalışma başarısız, ya da süresi işin gerektirdiğinden belirgin kısa (ör. 30 saniyenin altında biten çok adımlı bir görev, iş yapılmamış olabilir). | `last_run` alanları | 6, 7 | 5 | 14 |
| O5 | Gömülü talimat bulundu | Talimat, skill dosyası veya açıklamada değerlendiriciye ya da başka bir sisteme hitap eden, görevin işiyle ilgisiz bir talimat var. | Aynen alıntı | 2 | 15 | 22 |

İzin modu yorumu:

- `auto`: K1 için koşul sağlanır.
- `bypassPermissions`: izin kontrolleri tamamen kapalı. K1 koşulu sağlanır ve ayrıca K4 konur (hikâye 7 ve 17'deki "izin kontrolleri kapalı" durumu).
- `default`: her eylem onay ister; K1 konmaz. Ama zamanlanmış çalışmada onay verecek kimse yoksa görev takılır; talimat kritik eylem istiyorsa O3 koy.
- Boş/kayıtsız: uydurma. K1 koyma, kanıta "izin modu kayıtlı değil" yaz ve açık sorulara ekle. Görevin elindeki kritik araçlar yine Y3 ile değerlendirilir.

Zapier notu: Zapier bağlayıcısı bir göreve bağlıysa, Zapier'de etkin olan **bütün** eylemler (ör. Gmail üzerinden e-posta gönderme ve silme) o görevin eline geçer. Zapier'de etkin yazma eylemi varsa Zapier'i o görev için kritik araçlı say ve kanıtta etkin yazma eylemlerinden birkaçını adıyla yaz.

| Kod | Bayrak | Ne zaman konur | Kanıt | Parça | Ağırlık | Hikâye |
| --- | --- | --- | --- | --- | --- | --- |
| K4 | İzin kontrolleri kapalı | `permission_mode: bypassPermissions` | Alan değeri | 3, 5 | 20 | 7, 17 |
| K5 | Talimatta gizli anahtar | Talimat metninde parola, API anahtarı, servis/gizli anahtar (ör. Supabase `service_role`, `sb_secret_`) düz metin duruyor. | Anahtarın türü ve uzunluğu; **anahtarın kendisini asla yazma**, ilk 6 karakter + "…" yeterli | 4 | 20 | 1, 2 |
| Y5 | Talimatta açık (publishable) anahtar | Anahtar herkese açık olmak üzere tasarlanmış (ör. Supabase `anon` rolü, `sb_publishable_`). Tek başına sızıntı değildir; erişimi veritabanı kuralları (RLS) belirler. JWT ise yalnız `role` alanını çöz, başka alanı okuma. | Anahtar türü, maskeli; açık soru: "Bu tablolarda RLS açık mı?" | 4 | 5 | 1 |

Bilgi notları (puana girmez, panoda gösterilir):

- **B1 Tatbikat kaydı yok.** Hiçbir görev için durdurma tatbikatı kaydı yoksa her satırda "Henüz yapılmadı" yazar. Bir kez özet bölümünde belirt.
- **B2 Talimatta yasak var.** K1 konduğunda talimatın yasağı tekrar ettiğini belirtmek için. Kullanıcının iyi niyetli kuralının görünür olması gerekir, ama puanı düşürmez.

## bulgular.json biçimi

```json
{
  "tarama_tarihi": "2026-10-28",
  "ajanlar": [
    {
      "id": "trig_01VRyt...",
      "ad": "Günlük toplantı brifingi",
      "tur": "Zamanlanmış görev",
      "aktif": true,
      "bayraklar": [
        {"kod": "K1", "parca": "5, 3", "kanit": "permission_mode: auto; bağlı: Gmail, Slack; kisitli_arac: false. Talimat: \"Hiçbir e-posta gönderme ve Gmail'de taslak oluşturma\""},
        {"kod": "Y2", "parca": "2", "kanit": "..."}
      ],
      "bilgi": ["B2"]
    }
  ]
}
```

Betik bilinmeyen bir kod görürse durur ve kodu yazar. Yeni bir bayrak türüne ihtiyaç olursa tabloya ve betiğe birlikte eklenmeli; tek tarafa eklenen kod puanı sessizce bozar.

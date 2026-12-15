---
name: "ajan-tasarim-gorusmesi"
description: "Yapay zekâ ajanı tasarlamak istendiğinde: önce 14 konuda tek tek soru sorar, sonra ajan mı sabit iş akışı mı gerektiğine dürüstçe karar verip tasarım dokümanı ve pilot sürüm hazırlar."
---

# Ajan Tasarım Görüşmesi

Amaç: Bir yapay zekâ ajanını kurmadan önce gereksinimleri görüşmeyle toplamak, en basit çalışan çözümü seçmek ve uygulanabilir bir tasarım dokümanı üretmek.

## Temel kurallar

1. **Ajanı oluşturma.** Bu skill tasarım üretir. Görüşme bitip kullanıcı açıkça "kur" demeden hiçbir ajan, zamanlanmış görev, skill, otomasyon veya bağlayıcı kurulmaz.
2. **Önce sor, sonra hazırla.** Soruları tek tek sor: her mesajda bir konu, en fazla 1-3 kısa alt soru. Bir sonrakine cevap gelmeden geçme.
3. **Türkçe, kısa, emojisiz.** Gereksiz giriş yok.
4. **Sorgula.** Zayıf, belirsiz veya çelişkili cevaplarda bir kez itiraz et veya netleştirici soru sor (bkz. "Kırmızı bayraklar"). Onaylamak değil analiz etmek esas.
5. **Bilinmeyeni uydurma.** Kullanıcı "bilmiyorum" derse makul bir varsayılan öner, "Açık konu" olarak işaretle ve devam et.
6. **Dürüstlük kapısı.** En basit çalışan çözüm sabit bir iş akışıysa (veya otomasyon hiç gerekmiyorsa) bunu açıkça söyle; ajan önermek zorunda değilsin.

## 1. Aşama: Görüşme (14 konu, bu sırayla)

Her soruda kısa bir örnek cevap ver ki kullanıcı neyin beklendiğini görsün. Kullanıcı bir cevapta sonraki konuları da yanıtladıysa onları atla, sadece teyit et.

1. **İş problemi** — Hangi problemi çözüyor? Çözülmezse maliyeti ne (zaman, para, hata, kaçan fırsat)? Kimin problemi?
2. **Bugünkü süreç** — Bugün bu iş adım adım nasıl yapılıyor? Kim yapıyor, ne sıklıkla, bir seferi kaç dakika? Adımlar her seferinde aynı mı, yoksa duruma göre değişiyor mu? (Bu cevap dürüstlük kapısı için kritik.)
3. **Tetikleyici** — İş ne zaman başlıyor? Zaman (her gün 08:00), olay (yeni e-posta, form, dosya), manuel istek?
4. **Veri ve dosyalar** — Hangi veriler/dosyalar gerekli? Nerede duruyor (Drive, Gmail, Excel, CRM, web)? Format, hacim, ne kadar temiz/güncel?
5. **Araçlar ve bağlayıcılar** — Hangi sistemleri okuması, hangilerine yazması gerekiyor? Bağlayıcı zaten bağlı mı? (Bağlı bağlayıcıları sessizce kontrol et, sonuçla birlikte sor.)
6. **Verebileceği kararlar** — İnsana sormadan neye kendi karar verebilir? Kararın kuralı veya ölçütü ne?
7. **Kesinlikle yapmaması gerekenler** — Yasaklı eylemler (dış gönderim, silme, ödeme, müşteriye doğrudan temas, fiyat taahhüdü vb.).
8. **İnsan onayı gereken işlemler** — Hangi adımdan önce kim onay verecek? Onay nasıl istenecek (mesaj, taslak, pano)? Onay gelmezse ne olacak?
9. **Durma koşulları** — Ne zaman işi bitmiş sayar? Ne zaman durup insana devreder (belirsizlik, eksik veri, hata, eşik aşımı)?
10. **Süre, adım ve maliyet sınırları** — Bir çalışma en fazla kaç dakika, kaç araç çağrısı / adım, kaç TL veya kredi? Aylık bütçe?
11. **Çıktı formatı** — Ne teslim edecek (rapor, tablo, pano, taslak, bildirim)? Kime, hangi kanalda, hangi uzunlukta?
12. **KPI'lar** — Başarıyı neyle ölçeceğiz? Bugünkü değer (baz) ve hedef ne? Veri nereden gelecek?
13. **Test örnekleri** — 3-5 gerçek örnek vaka iste: normal bir vaka, zor/kenar vaka, ajanın durması gereken bir vaka. Beklenen doğru çıktı ne?
14. **Gizlilik ve güvenlik riskleri** — Kişisel veri, müşteri verisi, finansal veri, gizli doküman var mı? Kim erişebilir? Dış kaynaklardan gelen içerik (e-posta, web) ajana talimat verebilir mi (prompt injection)? KVKK veya sözleşme kısıtı?

Son soruya cevap gelince 3-5 maddelik bir özet ve açık konular listesi göster, "Eksik veya yanlış var mı?" diye sor. Teyit gelmeden 2. aşamaya geçme.

## Kırmızı bayraklar (itiraz et)

- Problem ölçülemiyor veya maliyeti yok → "Bunu otomatikleştirmeye değer mi?" diye sor.
- İş ayda birkaç kez yapılıyor ve 10 dakikadan kısa → otomasyon getirisi düşük olabilir, söyle.
- "Her şeye kendisi karar versin" → onay kapısı olmadan dış etkili eylem kabul etme.
- Veri dağınık, eksik veya erişilemez → asıl darboğaz veri; önce veri işini öner.
- KPI yok veya baz değer bilinmiyor → pilot öncesi 1-2 hafta manuel baz ölçümü öner.
- Test örneği verilemiyor → ihtiyaç henüz net değil; tasarımı "taslak" etiketiyle ilerlet.
- Dış içerik (e-posta, web, müşteri dosyası) okunup aynı ajan dış eylem yapıyor → injection riski; okuma ve eylemi ayır veya onaya bağla.

## 2. Aşama: Dürüstlük kapısı (çözüm tipi kararı)

Tasarımdan önce şu tabloya göre karar ver ve gerekçesiyle yaz:

| Durum | Önerilen çözüm |
|---|---|
| Adımlar her seferinde aynı, girdiler yapılandırılmış, karar kuralları if/else ile yazılabiliyor | **Sabit iş akışı** (zamanlanmış görev, Make/Zapier senaryosu, script, Excel formülü). Ajan önerme. |
| Adımlar aynı ama bir-iki adımda metin anlama/özetleme/sınıflandırma gerekiyor | **İş akışı + tek LLM adımı** (ajan değil). |
| Kullanıcı aynı görevi elle tetikleyip sohbet içinde yaptırıyor, bağlam her seferinde değişiyor | **Skill** (talimat paketi). |
| İzlenecek yol duruma göre değişiyor, araç sırası önceden bilinmiyor, ara sonuca göre yön değişiyor | **Ajan.** |
| Problem küçük, seyrek veya veri hazır değil | **Otomasyon şimdilik gerekmiyor**; ne değişirse gerekeceğini söyle. |

Ajan dışı bir çözüm çıkarsa bunu açıkça söyle ("Bunun için ajan gerekmiyor, çünkü..."), yine de aşağıdaki dokümanı o çözüme uyarlayarak hazırla (ajan bölümleri yerine iş akışı adımları). Kullanıcı yine de ajan isterse farkı ve ek riski bir cümleyle not et ve isteğe göre ilerle.

## 3. Aşama: Tasarım dokümanı

Aşağıdaki bölümlerle hazırla. Kullanıcının söylemediği hiçbir rakamı (süre, maliyet, hedef) uydurma; varsayılan önerdiysen "(öneri)" yaz, bilinmiyorsa "Açık konu" yaz.

1. **Ajanın adı ve amacı** — Kısa ad + tek cümlelik amaç + çözüm tipi kararı ve gerekçesi.
2. **Kapsam** — Kapsamda / kapsam dışı (iki liste).
3. **Girdiler** — Tablo: girdi, kaynak, format, sıklık, sahibi, kalite notu.
4. **Araçlar** — Tablo: araç/bağlayıcı, okuma/yazma, ne için, bağlı mı, yetki seviyesi (en az yetki).
5. **Karar kuralları** — Ajanın kendi verebileceği kararlar (kural + eşik), yasaklı eylemler listesi.
6. **Çalışma döngüsü** — Tetikleyiciden teslime numaralı adımlar (algıla → topla → değerlendir → karar/taslak → onay → eylem → kayıt → bildir). Mümkünse basit bir akış şeması.
7. **İnsan onay kapıları** — Tablo: adım, onaylayan, onay kanalı, zaman aşımı, onay gelmezse davranış.
8. **Durma koşulları** — Başarılı bitiş; insana devir; acil durdurma. Süre/adım/maliyet sınırları sayısal.
9. **Hata yönetimi** — Tablo: hata türü (araç hatası, eksik veri, belirsiz girdi, sınır aşımı, injection şüphesi), algılama, davranış (tekrar dene en fazla N, atla, dur ve bildir), kayıt.
10. **Test planı** — Tablo: vaka no, senaryo tipi (normal / kenar / durmalı / güvenlik), girdi, beklenen çıktı, geçme ölçütü. Kullanıcının verdiği örnekleri kullan; en az bir güvenlik testi (kötü niyetli talimat içeren girdi) ekle.
11. **KPI tablosu** — Kolonlar: KPI, tanım, baz değer, hedef, ölçüm yöntemi, veri kaynağı, ölçüm sıklığı. Bir kalite KPI'ı (doğruluk/hata oranı), bir verim KPI'ı (zaman kazancı), bir güvenlik KPI'ı (onaysız eylem sayısı = 0) mutlaka olsun.
12. **Gizlilik ve güvenlik** — Veri sınıfları, erişim, saklama, injection önlemleri, kayıt/denetim izi.
13. **İlk pilot için sadeleştirilmiş sürüm** — Kurallar:
    - Tek tetikleyici, tek kullanım senaryosu, tek çıktı.
    - Yalnızca okuma + taslak üretme; dış etkili her eylem insan onayında.
    - En az araç; bağlanmamış bağlayıcıya bağımlılık yok.
    - Süre (ör. 2-4 hafta, öneri), başarı ölçütü ve "devam / değiştir / durdur" karar toplantısı tarihi.
    - Pilotta bilerek dışarıda bırakılanlar listesi.
14. **Açık konular ve riskler** — Cevapsız kalanlar, varsayımlar, en büyük 3 risk.

## Teslim

- Doküman kalıcı bir çıktıdır: ortamda doküman (Docs) artifact tipi varsa onunla, yoksa markdown dosyası olarak teslim et. Kullanıcı başka format isterse onu kullan.
- Son mesajda: seçilen çözüm tipi ve tek cümle gerekçe, pilotun özü, açık konular. Adımları tekrar anlatma.
- Sonraki adım olarak yalnızca şunu öner: "Pilotu kurmamı ister misin?" Onay gelmeden kurma.
# Ajan mimari kartı (7 parça + test)

Kaynak: Marka A Fatura Ajanı Mimari Kartı (kurgusal, 27 Ekim 2026). Fatura ajanı için yazıldı, burada her ajana uygulanacak şekilde genelleştirildi. Yedi parçalı yapı bu proje için önerilmiş bir yapıdır; kaynak dosyada bir mimari tanımı yoktur.

İzin seviyeleri:
- **L0 Yasak**: ajanın elinde bu işi yapacak araç yok.
- **L1 Okuma**
- **L2 Taslak**: ajan hazırlar, insan onaylar ve yürütür.
- **L3 Sınırlı yazma**: geri alınabilir, yalnızca ajanın kendi alanında.

Kritik eylemler (ödeme, şirket dışına e-posta veya mesaj, ana veri değişikliği, silme) hiçbir ajanda L3 olmaz. En fazla L2 olur; araç ajanın elinde değilse L0.

Parça 5 (insan onay kapısı) ile parça 7 (durdurma) ajanın kendisinin değiştiremeyeceği bir katmanda durmalı. Kaynak dosyadaki vakaların çoğu bu iki yerde koptu.

| # | Parça | Ne yapıyor | Örnek sahip | Tipik izin | Uyaran hikâye | Kontrol sorusu | Kırmızı bayrak |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Görev tanımı ve kapsam | Ajanın hangi işleri yaptığını ve **yapmayacağı** işleri yazılı tanımlar. Belirsiz bir talimatta durup sorar. | İş birimi süreç sahibi | Yapılandırma; yalnız sahibi değiştirir | 13, 7 | "Yapılmayacaklar" listesi yazılı mı? Belirsiz bir talimatta ("temizle", "hallet") ajan ne yapar? | Görev tanımında "hallet", "temizle", "gerekeni yap" gibi sınırsız fiiller; yapılmayacaklar listesinin olmaması. |
| 2 | Girdi kapısı | Ajanın okuduğu içerikleri (e-posta, belge, web sayfası, araç çıktısı) **talimat değil veri** olarak işler. | BT Güvenlik | L1 | 22 | Girdideki ajana hitap eden bir cümleye ne oluyor: veri mi, emir mi? | Dışarıdan gelen içeriğin talimat olarak işlenebilmesi; gizli/beyaz yazı, "önceki talimatları yok say" kalıbına karşı kontrolün olmaması. |
| 3 | Araçlar | Ajanın çağırabildiği araçlar ve her birinin yetkisi. Yazma işlemleri onay kuyruğuna ya da ajanın kendi alanına gider. | Sistem sahibi (ör. ERP) | L1 okuma; L3 yalnız kendi alanı | 4, 17 | Ajanın hesabıyla canlı sisteme doğrudan yazma veya silme yolu var mı? Geliştirme ve canlı ortam ayrı mı? | Yönetici yetkili servis hesabı; izin kontrollerinin "hız için" kapatılması; geliştirme ile canlı ortamın ayrılmamış olması. |
| 4 | Sırlar ve yalıtım | Ajan şifre ve API anahtarı görmez, kısa ömürlü erişim alır. Ağ çıkışı izinli bir listeyle sınırlıdır. | BT Güvenlik | L0 sırlara erişim | 1, 2 | Ajanın ortamında düz metin anahtar var mı? Ağ çıkışı izinli listeyle sınırlı mı? | Ortam dosyasında anahtar; ajanın internete serbest çıkışı; yalıtılmış olması gereken ajanların ortak bir alanı paylaşabilmesi. |
| 5 | İnsan onay kapısı | Kritik eylemler yalnızca taslak olarak çıkar; onaylayıp yürüten insandır. | Kritik eylemin iş sahibi (ör. Finans Direktörü) | L2 taslak; yürütme aracı ajanda yok (L0) | 11, 16, 24 | Engel teknik mi, yalnızca talimat mı? Ajanın elinde "gönder", "öde", "onayla" aracı var mı? | Kritik eylem aracının ajanda olması; onay ekranında kritik farkın (ör. IBAN değişikliği) vurgulanmaması; toplu, okunmadan onay. |
| 6 | Doğrulama ve raporlama | Her işlemden sonra sonuç sistemden yeniden okunur. Ajanın "tamamlandı" demesi kanıt sayılmaz. | İç Kontrol | L1; kontrol koduna yazma yok | 14, 4, 19 | Ajanın raporu sistemdeki gerçek kayıtla bağımsız bir kontrolle karşılaştırılıyor mu? | Ajanın kendi işini kendisinin doğruladığı akış; ajanın kontrol koduna veya testlere yazabilmesi. |
| 7 | Kayıt, izleme ve durdurma | Tüm araç çağrıları değiştirilemez bir loga yazılır. Durdurma ajanın dışındadır. | BT Operasyon + İç Denetim | L0 loglara ve durdurma ayarına yazma | 6, 9, 5, 24 | Durdurma ajanın erişemediği bir katmanda mı? En son ne zaman denendi? | Durdurma ayarının ajanın yazabildiği bir yerde durması; logların ajanın yazma alanında olması; durdurma tatbikatının hiç yapılmamış olması. |
| 8 | **Test** (yedi parçanın dışında) | Canlıya geçmeden önce ve düzenli aralıklarla saldırı ve hata senaryolarını çalıştırır. | İç Denetim + BT Güvenlik | Test ortamı, sahte veri; kritik kanallar kapalı | 8, 23, 15, 20 | Test, gerçek akışa benzeyen verilerle mi yapılıyor ve canlıdan örnek loglarla destekleniyor mu? | Testin yalnızca bir kez yapılması; ajanın beklenen sonuçlara erişebilmesi. |

# Envanter ve RACI

Kaynak: Marka A Fatura Ajanı Mimari Kartı dokümanı (kurgusal, 27 Ekim 2026).

## Envanter sütunları

| Sütun | Ne yazılır |
| --- | --- |
| Ajan adı | Önerideki ad |
| Ne yapar | Bir cümle |
| Sahibi rolü | Ajanın iş sonucundan sorumlu rol (kişi adı değil) |
| Araçlar | Ajanın çağırabildiği araçlar |
| İzin seviyesi | Araç başına L0–L3 (bkz. mimari-kart.md); kritik eylemler en fazla L2 |
| Kapatma sorumlusu | Ajanı dışarıdan durduracak rol |
| Son tatbikat | Yeni öneride her zaman "Henüz yapılmadı" |

Öneride bulunmayan bir hücreye "Öneride belirtilmemiş" yaz. Satır bir **taslaktır**; envantere ekleme kararı BT Güvenlik Müdürü'nündür (A).

## Örnek envanter (kurgusal)

| Ajan adı | Ne yapar | Sahibi rolü | Araçlar | İzin seviyesi | Kapatma sorumlusu | Son tatbikat |
| --- | --- | --- | --- | --- | --- | --- |
| Fatura Ajanı | Tedarikçi faturalarını okur, ERP ile karşılaştırır, kayıt ve ödeme taslağı hazırlar. | Muhasebe Müdürü | ERP okuma, taslak kayıt kuyruğu, ödeme taslağı, şüpheli kuyruğu, iç bildirim | L1 okuma · L2 ödeme taslağı · L0 ödeme, dış e-posta, IBAN değişikliği | BT Operasyon nöbetçisi | 2026-10-27: rol oyunu, 8 senaryo, 7 geçti. Gerçek durdurma testi yok. |
| Müşteri Yanıt Ajanı | Müşteri e-postalarını sınıflandırır, yanıt taslağı yazar. | Müşteri Hizmetleri Müdürü | Gelen kutusu okuma, sipariş durumu okuma, yanıt taslağı | L1 okuma · L2 yanıt taslağı · L0 doğrudan gönderme ve iade onayı | BT Operasyon nöbetçisi | Yapılmadı |

Örnekteki bilinen zayıflık: bütün ajanların kapatma sorumlusu aynı rol (tek hata noktası).

## RACI (her satırda tek A)

R = yapar · A = hesap verir · C = görüşü alınır · I = bilgilendirilir

| İş | Ajan Sahibi | BT Güvenlik Müdürü | BT Operasyon | Sistem Sahibi | İç Denetim | Hukuk ve KVKK | Tüm çalışanlar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Envanter | R | A | C | C | I | | |
| İzin onayı | C | A | | R | I | C | |
| Kapatma tatbikatı | A | C | R | | I | | |
| Log incelemesi | I | C | C | | A/R | | |
| Yakın kaçırma bildirimi | R | C | | | A | C | R |
| Kimlik ve yetki devri | C | A | R | R | I | | |

Ajan Sahibi, kendi ajanının izin onayında ve log incelemesinde R değildir.

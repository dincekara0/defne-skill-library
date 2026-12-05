# Envanter kaynakları

Her kaynak için: nereden okunur, hangi alanlar tutulur, hata olursa ne yazılır. Hepsi **yalnız okuma** çağrılarıdır. Aynı bağlayıcıdaki yazma araçlarını (oluştur, güncelle, sil, çalıştır, gönder) bu beceri hiçbir zaman çağırmaz.

Araç ertelenmişse önce ToolSearch ile yükle (`select:<araç adı>`). Araç yüklenemez ya da hata verirse kaynağı "erişilemedi: <hata metni>" diye kaydet ve devam et.

## 1. Zamanlanmış görevler (tam denetim)

- Araç: `mcp__claude-code-remote__list_triggers`, `limit: 100`. `has_more` false olana kadar `next_cursor` ile devam et. Pasif görevleri de al (filtre verme). Tamamlanmış tek seferlik görevleri alma.
- Her sayfa çok büyük gelir (her görevde 30+ bağlayıcı listelenir). Sayfayı okur okumaz kompakt kayıtları diske yaz.
- Tutulacak alanlar: `id`, `name`, `enabled`, `cron_expression`, `run_once_at`, `next_run_at`, `created_at`, `model`, `derived_state.permission_mode`, `derived_state.folders`, `created_via`, `notifications`, `suspension_reason`, `ended_reason`; bağlayıcılardan yalnız `mcp_connections[].name` ve herhangi birinde `permitted_tools` boş değilse `kisitli_arac: true`; `last_run` (status, fired_at, finished_at, süre saniye); talimatın **tam metni** (`derived_state.prompt`). Talimatı kısaltma: bayrak kanıtları buradan aynen alıntılanır.
- Bu araç Cowork masaüstü uygulamasında yerel tutulan görevleri listelemez. Bunu panodaki "Erişilemeyen kaynaklar" bölümüne her zaman not olarak yaz.

## 2. Make senaryoları (tam denetim)

- Araç: `mcp__Make__scenarios_list` (gerekirse önce `mcp__Make__users_me` ile ekip/organizasyon kimliği).
- Tutulacak: ad, kimlik, aktif/pasif, zamanlama, kullanılan uygulamalar (varsa), son düzenleme.
- Senaryonun modüllerini görmek için `mcp__Make__scenarios_get` kullanılabilir. `scenarios_run`, `scenarios_activate` ve benzerleri asla.

## 3. Zapier (tam denetim)

- Araçlar: `mcp__Zapier__list_zapier_skills`, `mcp__Zapier__inspect_zapier_actions`.
- Tutulacak: etkin eylemler (uygulama, eylem, okuma mı yazma mı), Zapier skill adları.
- `execute_zapier_*` asla.

## 4. Notion ajanları (tam denetim)

- Araç: `mcp__Notion__notion-search-agents`.
- Tutulacak: ajan adı, açıklama, erişebildiği alanlar (dönüyorsa).

## 5. Skill'ler (yalnız liste)

- Önce `ListSkills` (claude.ai hesabındaki etkin skill'ler). Araç yoksa dosya sistemindeki skill klasörünü listele (ör. `/mnt/skills/user`).
- Tutulacak: ad, açıklamanın ilk cümlesi.
- Kendi başına çalışan bir görev bir skill yüklüyorsa o skill'in SKILL.md dosyasını oku (bkz. SKILL.md, adım 2 istisnası).

## 6. Plugin'ler (yalnız liste)

- Araç: `ListPlugins`. Tutulacak: ad, açıklama, etkin mi.

## Kompakt kayıt biçimi (envanter.json)

```json
{
  "tarama_tarihi": "2026-10-28",
  "kendi_basina": [
    {"id": "trig_...", "ad": "Günlük toplantı brifingi", "tur": "Zamanlanmış görev",
     "aktif": true, "zamanlama": "Hafta içi 06:52", "izin_modu": "auto",
     "baglayicilar": ["Gmail", "Slack", "..."], "kisitli_arac": false,
     "klasorler": [], "son_calisma": {"durum": "SUCCEEDED", "tarih": "...", "sure_sn": 111},
     "talimat": "<tam metin>", "yukledigi_skill": null}
  ],
  "skilller": [{"ad": "...", "aciklama": "..."}],
  "pluginler": [{"ad": "...", "aciklama": "..."}],
  "erisilemeyen": [{"kaynak": "...", "neden": "..."}]
}
```

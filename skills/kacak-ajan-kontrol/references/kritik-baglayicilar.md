# Kritik araçlı bağlayıcılar

Bir bağlayıcı, kart parça 5'teki kritik eylemlerden birini (şirket dışına mesaj veya e-posta, ödeme, paylaşma veya yayınlama, silme, ana veri değişikliği, başka ajanları yönetme) yapabilen en az bir araç içeriyorsa **kritik araçlıdır**. Bir bağlayıcının bağlı olması, o araçları ajanın eline verir; `permitted_tools` boşsa kısıtlama yoktur.

Liste kullanıcının hesabında Ekim 2026'da görülen bağlayıcılardan çıkarıldı. Listede olmayan bir bağlayıcı görürsen araç adlarına bak: `send`, `create`, `update`, `delete`, `trash`, `publish`, `deploy`, `share`, `run`, `execute`, `post`, `reply`, `forward` içeren araç varsa kritik say ve panoda "listede yoktu, araç adından sınıflandı" diye not düş.

| Bağlayıcı | Kritik araç örnekleri | Neden kritik |
| --- | --- | --- |
| Gmail | send_message, reply, forward, trash_thread | Dışarıya e-posta, silme |
| Slack | slack_send_message, slack_schedule_message | Kişilere/kanallara mesaj |
| Google_Calendar | create_event, update_event, delete_event, respond_to_event | Başkalarına davet gider, kabul/ret yanıtı |
| Google_Drive | share_file, trash_file, update_file | Paylaşma, silme |
| Notion | notion-create-pages, notion-update-page, notion-delete-pages, notion-move-pages | Ana veri değişikliği, silme |
| Supabase | execute_sql, apply_migration, delete_branch, pause_project | Canlı veritabanı (hikâye 4) |
| Make | scenarios_run, scenarios_activate, scenarios_delete | Başka otomasyonları çalıştırma ve durdurma |
| Zapier | execute_zapier_write_action, enable_zapier_action | 9.000+ uygulamada yazma |
| Claude_Code_Remote | create_trigger, update_trigger, delete_trigger, fire_trigger | Ajanları açıp kapatma, değiştirme (parça 7) |
| Netlify | deploy servisleri | Canlı siteye yayın |
| Higgsfield | publish_*, tiktok_prepare_publish, deploy_website | Herkese açık yayın |
| vidIQ | vidiq_instagram_publish_reel, vidiq_reply_to_comment, vidiq_update_video | Herkese açık yayın ve yanıt |
| Ahrefs | social-media-post-create, social-media-post-delete | Sosyal medyada paylaşım |
| Airtable | publish_form, update_view | Herkese açık form |
| Miro | board_share, space_share | Paylaşma |
| Zoom_for_Claude | meeting_create, meeting_delete, capabilities_invoke_write | Toplantı daveti, silme |
| Replit | yazma ve dağıtım araçları | Canlı uygulama |
| Supermetrics_Marketing_Analytics | manage_campaign, manage_social_media | Reklam harcaması, paylaşım |
| Canva, Todoist, Adobe_for_creativity | oluşturma, silme, paylaşma araçları | Paylaşma, silme |
| remote-devices (bilgisayar) | device_bash, osascript, send_imessage, computer_* | Kullanıcının bilgisayarında komut, iMessage gönderme |

Yalnız okuma bağlayıcıları (kritik değil): Firecrawl, Tavily, PubMed, PubCrawl, bioRxiv, Consensus, SciSpace, Scholar_Gateway, Clinical_Trials, Borsa_MCP, hale, Tripadvisor, Mermaid_Chart, Trimble_SketchUp, tldraw, Amplitude (okuma ağırlıklı), Fireflies (okuma).

Not: Claude_Docs ve Artifact ajanın kendi belgelerine yazar (L3 kendi alanı). Görev kendi panosunu güncelliyorsa kritik sayma; başkasının belgesini değiştiriyorsa Y4 ile aynı mantıkla değerlendir.

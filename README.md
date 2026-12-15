# Defne İncekara'nın Skill'leri

Eğitimlerimde ve işimde kullandığım skill'ler. Hepsi ücretsiz.
Kütüphanenin tamamı: https://defneincekara.com/claude-skills.html

| Skill | Ne yapar |
|---|---|
| [ai-second-brain](skills/ai-second-brain) | ChatGPT ve Claude geçmişini Obsidian'da bağlantılı notlara çevirir, Karpathy Wiki'yi kurar, iMessage ve /today, /ideas, /create komutlarıyla wiki'yi telefondan konuşulur hale getirir. Yazısı: [İkinci Beynini Kurmak](https://blog.defneincekara.com/p/ikinci-beyin-kurulumu). |
| [kacak-ajan-kontrol](skills/kacak-ajan-kontrol) | Yeni bir yapay zeka ajanı önerisini yedi parçalı mimari karta göre tarar; hesaptaki ajanların ve skill'lerin envanterini çıkarıp risklerini puanlar. |
| [ajan-tasarim-gorusmesi](skills/ajan-tasarim-gorusmesi) | Bir yapay zeka ajanı kurmadan önce 14 konuda tek tek soru sorar; ajan mı sabit iş akışı mı gerektiğine dürüstçe karar verir, tasarım dokümanını ve ilk pilot sürümünü hazırlar. |
| [dwg-analiz](skills/dwg-analiz) | AutoCAD DWG dosyalarını açık kaynak LibreDWG ile okur; katman, blok, metin, ölçü ve geometriyi çıkarır, planı görselleştirir. |

## Kurulum

**Claude Code:** skill klasörünü `~/.claude/skills/` altına kopyalayın, Claude Code'u yeniden açın.

```bash
git clone https://github.com/dincekara0/defne-skill-library.git
cp -r defne-skill-library/skills/ai-second-brain ~/.claude/skills/
cp -r defne-skill-library/skills/kacak-ajan-kontrol ~/.claude/skills/
cp -r defne-skill-library/skills/dwg-analiz ~/.claude/skills/
cp -r defne-skill-library/skills/ajan-tasarim-gorusmesi ~/.claude/skills/
```

**Claude uygulaması (claude.ai):** Ayarlar, Yetenekler bölümünden skill klasörünü zip olarak yükleyin. Hazır zip dosyaları: https://defneincekara.com/claude-skills/indir/ai-second-brain.skill, https://defneincekara.com/claude-skills/indir/kacak-ajan-kontrol.skill, https://defneincekara.com/claude-skills/indir/dwg-analiz.skill, https://defneincekara.com/claude-skills/indir/ajan-tasarim-gorusmesi.skill

## Lisans

MIT. Kullanabilir, değiştirebilir, paylaşabilirsiniz; lisans metnini korumanız yeterli. Ayrıntı: [LICENSE](LICENSE).

## Yeni skill eklemek

Her skill `skills/<skill-adı>/` altında kendi klasöründe durur. Klasörde en az bir `SKILL.md` bulunur; başındaki `name` ve `description` alanları skill'in ne zaman çalışacağını belirler. Yardımcı dosyalar `references/` ve `scripts/` altına girer.

---

## English

Claude skills I wrote and use in my own work, free to use under the MIT license. Each skill lives in its own folder under `skills/`. To install in Claude Code, copy a skill folder into `~/.claude/skills/` and restart. The full library: https://defneincekara.com/en/claude-skills.html

---
name: ai-second-brain
description: >-
  Kullanıcıyı adım adım ikinci beyin kurulumundan geçirir: ChatGPT ve Claude
  sohbet geçmişini Obsidian'da etiketli, birbirine bağlı notlara çevirir; Karpathy
  Wiki yapısını (raw/ ve wiki/ klasörleri, CLAUDE.md) kurar; Gmail, Granola ve
  NotebookLM bağlantılarını, iMessage Channels'ı ve /today, /ideas, /create
  komutlarını ekler. Charlie Hills'in MarTech AI bültenindeki "How to build a second
  brain with Obsidian and Claude Code" kurulumunun Defne İncekara uyarlamasıdır. Şu
  taleplerde kullan: "ikinci beyin kur", "Karpathy wiki kur", "ChatGPT dışa aktarımımı
  ne yapacağım", "sohbetlerimi Obsidian'da düzenle", "Obsidian + Claude Code kurulumu",
  "iMessage'dan wiki'me yazmak istiyorum", "/today komutu kur". English triggers too:
  "set up my second brain", "build the Karpathy wiki", "follow Charlie's newsletter
  setup", "organise my AI conversations", "I exported my ChatGPT data what now".
  Kullanıcı üç adımdan yalnız birini (Yapay Zeka Beyni, Karpathy Wiki, Channels ve
  komutlar) anarsa da kullan.
---

# İkinci Beyin: Obsidian + Claude Code

Bu kurulumu Charlie Hills'in MarTech AI bülteninden aldım ("How to build a second brain with Obsidian and Claude Code") ve Türkçeye, kendi anlatımıma uyarladım. Fikir basit: masaüstünde duran dışa aktarım dosyaları ve dağınık araştırma notları, telefondan konuşabildiğin canlı bir wiki'ye dönüşüyor.

Üç adım var. Kullanıcı üçünü birden de yapabilir, yalnız birini de. İlk iş hangisini istediğini sor.

1. **Yapay Zeka Beyni.** ChatGPT ve Claude geçmişini dışa aktar, Obsidian'da etiketli ve bağlantılı markdown notlara çevir.
2. **Karpathy Wiki.** `raw/` ve `wiki/` klasörlerini, Karpathy'nin CLAUDE.md talimat dosyasıyla kur. Claude Code ham araştırmadan yaşayan bir wiki derlesin.
3. **Canlı wiki.** Bağlantıları ekle (Gmail, NotebookLM, Granola), iMessage Channels'ı kur, /today, /ideas ve /create komutlarını oluştur.

## Bu skill nasıl kullanılır

Karşındaki büyük ihtimalle teknik biri değil. Birçoğu Terminal'i ilk kez açıyor. Sade Türkçe konuş, komut satırını bildiğini varsayma, her komuttan önce ne yaptığını tek cümleyle söyle.

Bu skill bir sohbeti yönetir. Her adımda iki tür iş var: Claude Code'un yapabildikleri (klasör açmak, dosya indirmek, başka skill kurmak, komut dosyası yazmak) ve yalnız kullanıcının yapabildikleri (OpenAI'den dışa aktarım istemek, macOS ayarlarından izin vermek, tarayıcıda NotebookLM'e giriş yapmak). Hangisinin hangisi olduğunu açıkça söyle. Top kullanıcıdayken dur ve bekle.

Kullanıcı "1. adımı zaten yaptım, geç" ya da "sadece 3. adımı yapalım" derse öyle yap. Önce neyin kurulu olduğunu doğrula, sonra oradan devam et.

## Adım 0: Başlamadan önce kontrol

Hiçbir şeye dokunmadan önce neyin kurulu olduğunu sor:

> Başlamadan kısa bir kontrol. Şunlar hazır mı?
>
> - Claude Code kurulu ve çalışıyor mu? (Şu an kullanıyorsan evet.)
> - Obsidian bilgisayarında var mı? (obsidian.md adresinden ücretsiz.)
> - ChatGPT ya da Claude için veri dışa aktarımı istedin mi? (OpenAI'ninki 1 ile 3 gün sürüyor; şimdi başlatıp sonra döneriz.)

Obsidian yoksa https://obsidian.md adresini ver ve kurulana kadar bekle. ChatGPT dışa aktarımı istenmediyse önce onu başlat (Adım 1'de anlatılıyor), o arka planda hazırlanırken diğer işlere geçersiniz.

Beynin nerede duracağını da sor. Varsayılan: `~/Desktop/Brain`. Tek kelime, boşluksuz. Charlie klasöre "LLM Brain" adını verdiğinde boşluk yüzünden sorun yaşamış. Kullanıcı itiraz etmezse `Brain` kullan.

## Adım 1: Yapay Zeka Beynini kur

Amaç: yılların ChatGPT ve Claude sohbetlerini etiketli, birbirine bağlı, aranabilir bir Obsidian kasasına çevirmek.

### 1a. Dışa aktarımları iste (bunu kullanıcı yapar)

Bu adım yalnız kullanıcıya ait. İkisini de anlat.

**ChatGPT (önce bu, 3 güne kadar sürebiliyor):**

> chatgpt.com'a gir, sağ üstteki profil simgene tıkla. Settings, Data Controls, "Export data". OpenAI sana bir indirme bağlantısı e-postalayacak. İsteği gönderince bana haber ver.

**Claude (yaklaşık 5 dakikada gelir):**

> claude.ai'ye gir, sol alttaki profil simgene tıkla. Settings, Privacy, "Export Data". E-posta 5 dakika içinde gelir. İki ZIP dosyasını da indirip açınca bana söyle.

Kullanıcı onaylayana kadar bekle. "ChatGPT'ninki günler sürecek, bu arada ne yapayım" derse Adım 2'ye (Karpathy Wiki) geç; dışa aktarımlara bağlı değil.

### 1b. Kasayı kur (bunu Claude Code yapar)

Kullanıcı iki dışa aktarım klasörünü masaüstünde açtıktan sonra:

```bash
mkdir -p ~/Desktop/Brain
```

Sonra kullanıcıdan iki klasörü sürükleyip `~/Desktop/Brain` içine bırakmasını iste. Onaylayınca kontrol et:

```bash
ls ~/Desktop/Brain
```

İki klasör de oradaysa kullanıcıya şunu söyle:

> Obsidian'ı aç. "Open folder as vault" seçeneğine tıkla ("Create new vault" değil). Masaüstüne gidip Brain klasörünü seç. Açılınca bana söyle.

### 1c. Her şeyi düzenle (bunu Claude Code yapar, asıl sihir burada)

Kasa Obsidian'da açıldıktan sonra kullanıcının Brain klasöründe yeni bir Claude Code oturumu başlatması gerekiyor:

> Yeni bir Terminal penceresi aç (Cmd+Boşluk, "Terminal" yaz, Enter). Şunu yapıştır:
>
> ```bash
> cd ~/Desktop/Brain
> claude
> ```

Claude Code o pencerede açılınca şu promptu yapıştırmasını iste:

> Organise this folder into an Obsidian vault. Convert all my ChatGPT and Claude conversations into individual markdown files with proper frontmatter (title, date, tags, category). Then launch 10 sub-agents to go through every conversation and smartly tag things: names, people, places, recurring themes, projects, and topics. Link everything together with wikilinks so the Obsidian graph connects related conversations.

Bu birkaç dakika sürer ve 10 alt ajan paralel çalışır. Bitince kullanıcıya:

> Obsidian'ı aç, Cmd+G'ye bas (Windows'ta Ctrl+G), Graph View açılsın. Her sohbetin artık etiketli, bağlantılı bir not. Biraz dolaş.

## Adım 2: Karpathy Wiki'yi kur

Yapay Zeka Beyni geçmişi düzenler. Karpathy Wiki ise her yeni araştırmayla büyüyen yaşayan bir bilgi tabanı. Kullanıcı ham kaynakları `raw/` klasörüne atar, Claude Code `wiki/` klasöründe düzenli makaleler derler.

Karpathy'nin şu cümlesini kullanıcıyla paylaşmaya değer: "Obsidian is the IDE. The LLM is the programmer. The wiki is the codebase." (Obsidian geliştirme ortamı, dil modeli programcı, wiki de kod tabanı.)

### 2a. Yapıyı kur (bunu Claude Code yapar)

Aynı Brain klasöründe iki alt klasörü aç ve Karpathy'nin talimat dosyasını indir:

```bash
mkdir -p ~/Desktop/Brain/raw ~/Desktop/Brain/wiki
curl -L https://gist.githubusercontent.com/karpathy/442a6bf555914893e9891c11519de94f/raw -o ~/Desktop/Brain/CLAUDE.md
```

İndirmenin çalıştığını kontrol et:

```bash
ls -la ~/Desktop/Brain/CLAUDE.md
```

`curl` başarısız olursa yedek yol: gist adresini (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) WebFetch ile oku, içeriği Write aracıyla `~/Desktop/Brain/CLAUDE.md` dosyasına yaz.

### 2b. Kaynakları raw klasörüne koy (kullanıcı seçer)

İki yol var, kullanıcı seçsin.

**A. Sürükle bırak.**

> Finder'da raw klasörünü aç. Başlamak için tek bir konuda 5 ile 10 kaynak bırak: PDF'ler, kaydettiğin yazılar, transkriptler, notlar. Bitince bana söyle.

**B. NotebookLM'den çek.** Bunun için NotebookLM skill'i gerekir. Kullanıcı bu yolu seçerse skill'i kur ve girişte ona eşlik et (kurulum Adım 3a'da, NotebookLM bağlantısıyla aynı). Kurulunca not defterinin adresini iste ve şunu çalıştır:

> Pull all the sources from this NotebookLM notebook and save them as files in ~/Desktop/Brain/raw: [kullanıcının yapıştırdığı adres]

### 2c. Wiki'yi derle (bunu Claude Code yapar)

Kaynaklar `raw/` içine girdikten sonra:

> Process every source in ~/Desktop/Brain/raw using the wiki instructions in ~/Desktop/Brain/CLAUDE.md. For each source, write a summary page in the wiki folder, create or update relevant topic and concept pages, add wikilinks between related pages, and maintain an index file listing every wiki page with a one-line description.

Birkaç dakika sürer. Bitince kullanıcıya Obsidian'da `wiki/` klasörüne geçip Cmd+G ile grafiği açmasını söyle.

### 2d. Sürekli iyileştir

Kullanıcıya sonrasını anlat:

> Wiki ilk denemede kusursuz olmayacak, olması da gerekmiyor. Claude Code'a düzeltme söyle: "bu sayfayı ikiye böl", "bu ikisini birleştir", "burayı detaylandır". Karpathy düzenli bakım da öneriyor: bir iki haftada bir Claude Code'dan "wiki'de çelişkileri, hiçbir yere bağlanmayan sayfaları ve eksik kavram sayfalarını kontrol et" iste.

## Adım 3: Wiki'ye nabız ver (bağlantılar, Channels, komutlar)

Bu adım duran bir wiki'yi telefondan konuşabildiğin bir şeye çevirir. Üç alt adım var.

### 3a. MCP bağlantıları

Önce kurulmaya değer üç bağlantı:

- **Gmail:** iletilen yazılar, araştırma bağlantıları, e-posta yazışmaları
- **Granola:** toplantı transkriptleri, kararlar, aksiyonlar
- **NotebookLM:** mevcut not defterlerini çekmek

Kullanıcının istediği her biri için Claude Code'a şunu söyle:

> Connect to my [Gmail / Granola / NotebookLM] so you can pull new content into the wiki.

NotebookLM'in kurulumunda Claude Code'un dışında yapılması gereken tek seferlik bir tarayıcı girişi var. Kullanıcıya eşlik et:

1. Claude Code'da şunu çalıştır: `Install the NotebookLM skill so I can pull sources from my notebooks.`
2. Kurulum bitince kullanıcıya:

> Yepyeni bir Terminal penceresi aç (bunu Claude Code'un içinde çalıştırma). Şunu yaz:
>
> ```bash
> notebooklm login
> ```
>
> Bir tarayıcı açılacak. Google hesabınla giriş yap, NotebookLM ana sayfası tam yüklenene kadar bekle, sonra Terminal'e dönüp Enter'a bas. O Terminal penceresini kapat. Bu kadar.

### 3b. iMessage Channels

Charlie'nin "insanlar buna bayılıyor" dediği kısım. Kullanıcı Mac'inde kendi numarasına gelen iMessage'ları dinleyen bir servis kurar; servis mesajı wiki'ye göre işler ve aynı yazışmada cevap verir.

> Terminal'de şunu çalıştır:
>
> ```bash
> claude --channels plugin:imessage@claude-plugins-official
> ```

Claude Code iki macOS izni isteyecek. İkisini de yalnız kullanıcı verebilir; ne yapacağını anlat:

> **1. Terminal için Full Disk Access.** macOS sorabilir, sormazsa elle yap: System Settings, Privacy & Security, Full Disk Access, Terminal'i aç. Bu, Claude Code'un gelen iMessage'ları okumasını sağlar.
>
> **2. Messages için Automation izni.** Claude Code ilk kez cevap göndermeye çalıştığında macOS, Terminal'in Messages'ı kontrol edip edemeyeceğini soracak. Allow'a tıkla.

İki izin de verildiyse dene:

> Telefonundan iMessage'ı aç, kendi numarana bir mesaj at. Birkaç saniye içinde Claude Code mesajı görür, wiki'ne göre işler ve aynı yazışmada cevap verir.

Kullanıcıya baştan söyle: Mac'te Claude Code kapanırsa Channels dinlemeyi bırakır. Kaldığı yerden devam etmek için `claude --resume`, ya da bir oturumu arka planda açık tutmak.

### 3c. Komutları oluştur (bunu Claude Code yapar)

Başlangıç için üç komut. Her biri için promptu kullanıcıya ver ve Claude Code'a yapıştırmasını iste. Claude Code komut dosyasını kaydetmek için yazma izni isteyecek, kullanıcı onaylar.

**/today: günün planı** (Gmail, Google Takvim ve wiki gerekir)

> Create a slash command called /today that reads my Google Calendar for today's meetings, checks my Gmail for anything urgent, and cross-references both against my wiki for relevant context on the people and projects involved. Give me a prioritised plan for the day. Save it as a file so I can run /today any time.

**/ideas: içerik fikirleri** (Granola, Gmail ve wiki gerekir)

> Create a slash command called /ideas that reads my recent Granola meeting transcripts, latest Gmail threads, and wiki pages, finds patterns and emerging topics across all of them, and generates ideas for content I should create, topics I should write about, and opportunities I might be missing. Save it as a file so I can run /ideas any time.

**/create: içerik taslağı** (wiki gerekir)

> Create a slash command called /create that takes a topic or idea as input, pulls relevant context from my wiki, and produces a finished piece of content in my voice. It should be able to write posts, newsletter drafts, video scripts, and infographic outlines. Save it as a file so I can run /create any time.

Kaydedildikten sonra komutlar telefondan da çalışır. Kullanıcı kendine iMessage'dan `/today` yazınca günlük brifingi alır.

## Kapanış

Üç adım bitince kullanıcıya elinde ne olduğunu söyle:

- Geçmişteki bütün yapay zeka sohbetleri, Obsidian'da etiketli ve birbirine bağlı
- Her yeni araştırmayla büyüyen yaşayan bir wiki
- Telefondan iMessage ile bu wiki'yle konuşabilme
- Günü toplayan, içerik fikri çıkaran ve taslak yazan üç komut

Bir sonraki hamleyi öner: `raw/` klasörüne yeni bir kaynak at, sonra kendine iMessage'dan `/create [o kaynaktan bir konu]` yaz. Döngünün kapandığını o an hissedersin.

Bir adımda takıldıysa baştan başlatma. Orijinal bültene yönlendir ve takıldığı noktayı birlikte çözmeyi teklif et.

## Sık yaşanan sorunlar

- **Klasör adında boşluk var** ("Brain" yerine "LLM Brain"). Claude Code'un dosya yolları bozulur. Her zaman tek kelimelik klasör adı kullan.
- **Kullanıcı `cd` yapmadan `claude` çalıştırıyor.** Claude Code, Terminal hangi klasördeyse oradan okur. `cd` atlanırsa alt ajanlar dışa aktarım dosyalarını göremez. Her düzenleme ya da işleme adımından önce çalışma klasörünü yeniden doğrula.
- **NotebookLM girişi Claude Code'un içinde deneniyor.** Ayrı bir Terminal penceresinde yapılmalı, yoksa tarayıcıya geçiş başarısız olur.
- **Mac uyuyunca ya da Claude Code kapanınca Channels duruyor.** `claude --resume` geri getirir. Bozuldu sanmasın diye kullanıcıya baştan söyle.
- **Full Disk Access seçeneği görünmüyor.** macOS bazen izinden sonra Terminal'in yeniden başlatılmasını ister. Terminal'i tamamen kapat (Cmd+Q) ve tekrar aç.
- **Gist indirmesi başarısız.** Adım 2a'daki WebFetch ve Write yoluna geç.

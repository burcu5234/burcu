---
name: kinetik-reels
description: Ahlatcı Portföy'ün onaylı hareketli yazı (kinetik) Reels tarzında seslendirmeli video üretir. Kullanıcı Reels videosu, "aynı tarzda video", "fon serisinin sonraki bölümü" veya bir metnin videoya dönüştürülmesini istediğinde kullan. Kameraya konuşan kişi çekimi için değil (onun için roportaj-reels-formati).
argument-hint: "[onaylı metin veya bölüm konusu]"
---
İstek: $ARGUMENTS

Onaylı örnek: `icerikler/2026-12-27-reels-fon-ne/kinetik/bolum1.html`. Yeni bölüme bu dosyayı kopyalayarak başla, sahne içeriklerini değiştir.

## Değişmez kurallar
- **Kapanış: düz zeminde yalnızca logo, hareketsiz.** Tek renk #2B1A12, `marka/logo/koyu-zemin.png` ortada. Desen, ışık, logo animasyonu, başlık, "Takip edin" yok. 0,3 sn yumuşak geçişle gelir.
- "Yatırım tavsiyesi değildir." kapanıştan önceki sahnenin en altında (y=1550, 38 px), altyazının altında, en az 2,5 sn görünür. O sahnenin ortasında yalnızca büyük başlık ve "bir sonraki videoda" bulunur. Risk bilgisi anlatımda geçer; değer veya getiri anlatılan bölümlerde düşebileceği de söylenir.
- Kullanıcının onayladığı metin aynen seslendirilir ve altyazıda aynen akar.
- Fon veya seçenek kartları eş renk ve eş vurgulu olur; birini öne çıkarmak öneri sayılır.
- Değer sahnesinde artış ve düşüş eşit sürede, düşüş başlangıcın altına iner. Yükselen ok, para yığını yok. Oran çağrıştıran çizimde "Temsilî gösterimdir."
- Renk, yazı ve ton: `marka/marka-kilavuzu.md`. Uyum: `marka/uyum-kurallari.md`.

## Tarz
1080 × 1920, 30 fps. Açık zemin, arkada soluk halkalar ve gezinen gold ışık.
- **Açılış:** İri, sıkı başlık (Poppins 800) kelime kelime bulanıktan netleşir; altta eğik kart şeridi akar. İlk kelime 0. saniyede ekranda.
- **Vurgu sahnesi:** Gri küçük satır + dev kelime + gold noktalama + arkasında açık gold şerit.
- **Bölümler:** Gold etiket (`1 / 4 PARANIZ`), başlık, sağ üstte ilerleme noktaları, arkada dev kontur rakam. Beyaz kart eğik gelip düzelir. Başlık bulanıklaşarak yukarı çıkar, yenisi alttan gelir.
- **Çıkartmalar:** Playfair italik küçük etiket, yaylanarak gelir.
- **Liste sahnesi:** Kartlar alttan yelpaze gibi açılır, altında koyu hap etiket.
- **Altyazı:** y=1440, en çok 5-6 kelime, önemli kelime gold (`*kelime`). 960 px'i geçmez.

## Adımlar
1. **Metin:** Onaylı metin yoksa `metin-yazari`, sonra `uyum-editoru`; kullanıcı onayını al. 75-85 kelime yaklaşık 35 sn eder.
2. **Ses:** Kullanıcı kayıt verdiyse onu kullan. Yoksa ElevenLabs `creative_generate_speech`: ses **Zuhal** `Xen0soH4tcGo78ododZU`, model `eleven_v4`, `generations_count: 1` (bir bölüm yaklaşık 520 kredi). Aynı metni yeniden üretmeden önce kullanıcıya sor. Dosyayı `fallback_download_url` ile indir; kelime zamanları durum yanıtındaki `words` alanındadır. Kullanıcı kaydında zamanlar için `creative_transcribe_audio`.
3. **Sahne:** `bolumN.html`. Hareketler `koy(el, t, giriş, çıkış, {dx,dy,r,s,b,...})` ile. İç içe ögelerin çıkışı ana kartla aynı saniyede olmalı, yoksa ekranda kalır.
4. **Eşleme:** `altSes([[cümle, [kelime başlangıçları]]...], son)` ve `H` çıpaları (`[video sn, sahne sn]`). Kelime zamanına baştaki 0,1 sn boşluğu, varsa eklenen nefesi ekle.
5. **Geçiş sesleri:** `olaylarN.json` (biçim `araclar/kinetik/ses.py` içinde).
6. **Kontrol kareleri:** `node araclar/kinetik/render.js bolumN.html KLASOR 0,2,5,...` Taşma, üst üste binme, boş kare ara; her geçişten ardışık birkaç kareye bak.
7. **Üretim:** `araclar/kinetik/uret.sh bolumN.html sesN.mp3 olaylarN.json cikti/bolumN.mp4 SURE [NEFES_SN NEFES_SURE]` (yaklaşık 40 sn).
   Ses henüz yoksa SES yerine `-` yaz: altyazılı sessiz taslak çıkar. Çok sahneli bölümlerde `kinetik/zaman2.py` + `bolum2.html` düzenini kopyala; tüm zamanlar kelime listesinden hesaplanır.
8. **Uyum:** Örnek kareleri ve ekran yazılarını `uyum-editoru` ajanına ver; DURDUR varsa final diye sunma. Sonra videoyu kullanıcıya gönder.

Bağımlılıklar: Playwright/Chromium, ffmpeg, Python numpy.

---
name: seslendir
description: Onaylı bir metni ücretsiz Gemini Achernar sesiyle Türkçe seslendirir ve mp3 verir. Kullanıcı "bunu seslendir", "Achernar ile oku", "videoma ses lazım" dediğinde veya herhangi bir video için yalnızca ses dosyası istediğinde kullan. Hareketli yazılı Reels'in tamamı için kinetik-reels.
argument-hint: "[seslendirilecek metin]"
---
Metin: $ARGUMENTS

## Değişmez kurallar
- Metin aynen okunur; kelime ekleme, çıkarma, düzeltme yok. Yazım hatası veya `marka/uyum-kurallari.md`ye aykırı ifade görürsen üretmeden önce söyle.
- Yalnızca yayımlanacak metin gönderilir. Ücretsiz katmanda Google girilen metni kullanabilir; şirket içi bilgi, kişisel veri gönderme.
- Kota sınırlı: metin başına bir üretim. Yeniden üretim yalnızca kontrol FARK verirse (bir kez) veya kullanıcı isterse.
- Fon serisinin 1. ve 2. bölümü Zuhal (ElevenLabs) sesiyledir. O seriye Achernar sesi istenirse ses değişeceğini önce söyle.
- Anahtarı sohbette isteme, dosyaya veya komuta yazma.

## Adımlar
1. Metni olduğu gibi geçici klasöre `metin.txt` olarak yaz. Sayı ve kısaltmaların nasıl okunacağı belirsizse kullanıcıya sor.
2. `python3 araclar/kinetik/seslendir.py metin.txt ses.mp3` (ses Achernar, hız 1.06; kullanıcının onayladığı ayar). Başka hız: `... ses.mp3 Achernar 1.15`.
3. Araç okunanı metinle karşılaştırır. Gemini bazen okuma tarifini de sesli okur.
   - Çıkış 0: kelimeler aynı.
   - Çıkış 2: FARK satırlarına bak. Başta fazladan cümle veya eksik kelime varsa bir kez yeniden üret. Yalnızca yazım farkıysa (sayı, kısaltma) kullanılabilir; farkı kullanıcıya yaz. "KONTROL YAPILAMADI" ise sesin kontrol edilmediğini söyle.
   - Çıkış 3: kota dolu. Bekleyip durmadan deneme; kullanıcıya söyle, AI Studio kota sayfası: https://aistudio.google.com/rate-limit
   - Çıkış 4: anahtar yok veya geçersiz. Bilgisayardan ortam ayarları → Network secrets: adres `generativelanguage.googleapis.com`, başlık `x-goog-api-key`, ön ek boş.
4. mp3'ü kullanıcıya gönder; süreyi ve kontrol sonucunu yaz. Sesi sen duyamazsın: vurgu ve telaffuz için kullanıcının dinlemesini iste.
5. Kullanıcı onaylarsa ve ses bir içeriğe aitse o içeriğin klasörüne koy; aynı kayıt bir daha birebir üretilemez.

Video da istenirse `kinetik-reels` adımlarına geç; Gemini kelime zamanı vermez, zamanlar için `creative_transcribe_audio` kullan (kredi harcar).

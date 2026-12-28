# Fon tam olarak ne? (Reels serisi, "Finansın İçinden")

**Format:** 1080 × 1920, 30-35 sn. **Kitle:** Fonu duymuş, ne olduğunu bilmeyen kişi.
**Sıra:** 1 Fon ne, 2 Fon çeşitleri, 3 Para piyasası, 4 Altın, 5 Hisse senedi, 6 Katılım.
**Serinin imzası:** Fon bölümleri "Herkes ... konuşuyor. Ama ... ne?" kalıbıyla açılır, her bölüm aynı dairenin içini açar ve sıradaki bölümü söyleyerek kapanır.
**Ses:** Sakin, sohbet eder gibi; saniyede en çok 2,5 kelime. Müzik çok geride, ritimsiz.

## Bölüm 1: Fon tam olarak ne? (38,4 sn, `kinetik/bolum1.html`, seslendirme: ElevenLabs Zuhal): metin kullanıcı onaylı, değiştirilmez
Tarz: kullanıcının verdiği referans (@riwayaat_marketingagency, reel DgE5ONZoQLV). İri sıkı başlık, bulanıktan netleşen kelimeler, eğik gelen beyaz kartlar, kontur rakam, kart yelpazesi, daire geçişli final. Düz daireli ilk taslak ve 3B küre filmi beğenilmedi.

| Süre | Seslendirme | Görüntü |
|---|---|---|
| 0-5,3 | Herkes fon konuşuyor. Ama fon tam olarak ne? | Akan "Fon ne?" kartları, dev "ne?" |
| 5,5-11,3 | Diyelim ki bir miktar paranız var ve yatırım yapmak istiyorsunuz. Sizin gibi birçok kişi daha var. | Para kartı, yazılan cümle, çoğalan kişiler |
| 11,4-16,6 | Herkesin parası tek bir havuzda toplanıyor. İşte bu havuza yatırım fonu deniyor. | Paralar daireye dolar |
| 16,7-22 | Havuzu portföy yöneticileri yönetiyor. Siz de koyduğunuz para oranında pay sahibi oluyorsunuz. | Yönetenler ve pay kartı |
| 22,1-27 | Havuzun değeri artarsa payınızın değeri de artar. Düşerse, o da düşer. | İki çubuk birlikte artar, eşit sürede başlangıcın altına iner |
| 27,1-31,4 | Peki bu para nereye yatırılıyor? İşte o, fonun çeşidine göre değişiyor. | Dört kartlık yelpaze |
| 32-36 | Fon çeşitlerini de bir sonraki videoda anlatalım. | Büyük "Fon çeşitleri bir sonraki videoda", en altta "Yatırım tavsiyesi değildir." |
| 36-38,4 | (ses yok) | Düz koyu zeminde yalnızca logo, hareketsiz |

Uyum ön kontrolü (metin): GEÇTİ. Görüntü: DÜZELT, fon çeşidi kartları eşitlendi ve ok sağa çevrildi; düzeltilen kare ikinci kez uyum editörüne gösterilmedi.

## Bölüm 2: Fon çeşitleri (59 sn, `kinetik/bolum2.html`)
**Durum:** Seslendirmeli video hazır (59 sn, `cikti/bolum2.mp4`). Ses: kullanıcının ElevenLabs kaydı, Zuhal (`kinetik/ses2.mp3`); kelime anları `kelimeler2.json`. Görsel dil kullanıcı onaylı (28.12.2026): telefon listesiyle açılış, her tür için hacimli görsel (`kinetik/gorsel/altin.py`, `sahneler.py`). Altın külçe yığını, kullanıcı isteğiyle marka kılavuzuna istisnadır. Ses değişirse kelime başlangıçları `python3 kinetik/zaman2.py kelimeler2.json` ile verilir; sahneler, altyazı ve geçiş sesleri kendiliğinden yeniden zamanlanır.
**Dayanak:** III-52.1 md. 6/1 (10 şemsiye fon türü), md. 1/2 (kapsam dışı fonlar). "Hisse senedi yoğun fon" ayrı tür değil, niteliktir (md. 6/2).

**Metin kullanıcı onaylı (28.12.2026), değiştirilmez:**

Altın fonu, hisse senedi fonu, katılım fonu... Hepsi fon ama hepsi aynı değil.
Aralarındaki fark, çoğunlukla içinde ne olduğu.
Ağırlıkla altın yer alıyorsa, altın fonu.
Şirketlerin hisseleri yer alıyorsa, hisse senedi fonu.
Tahvil ve bono gibi araçlar yer alıyorsa, borçlanma araçları fonu.
Vadesine kısa süre kalmış mevduat, bono gibi araçlar yer alıyorsa, para piyasası fonu.
Faize dayalı araçlara yer verilmiyorsa, katılım fonu. Altın katılım fonu da bunlardan biri.
Farklı fonları bir araya getiriyorsa fon sepeti, bu türlerin dışında kalıyorsa değişken fon. Serbest fonlar ise yalnızca nitelikli yatırımcılara yönelik.
Yani bir fonun adı, çoğu zaman içinde ne olduğunu da anlatıyor. İçindekiler değiştikçe riski de değişiyor.
Bu yüzden fonları ayrı ayrı ele almak istedik. Bir sonraki videoda para piyasası fonlarıyla başlıyoruz.

Ekran notu (8'li tabloda): "Tebliğde garantili ve koruma amaçlı fonlar da yer alır." Kullanıcı isteğiyle bu iki tür ile ayrı kurallı fonların (borsa yatırım, gayrimenkul, girişim sermayesi) sahneleri çıkarıldı.

Şirket uyumuna: Serbest kartındaki kısa nitelikli yatırımcı notu yeterli mi?

## Bölüm 3: Para piyasası fonu ne? (yaklaşık 32 sn)
Herkes para piyasası fonu konuşuyor. Ama içinde ne var?
Havuzu hatırlayın. Bu havuzdaki para, vadesine az kalmış araçlara gider.
Biri mevduat. Biri, vadesinin dolmasına az kalmış bono ve tahvil. Bir diğeri ters repo: menkul kıymet karşılığında, kısa süreliğine borç vermek.
Hepsinin ortak yanı, vadelerinin dolmasına az kalmış olması. Getirisini en çok faizler etkiler.
Ama bu bir mevduat hesabı değil, fon. Getirisi garanti değildir, değeri düşebilir.
Sıradaki bölümde altın fonunun içini açıyoruz.

## Bölüm 4: Altın fonu ne? (yaklaşık 30 sn)
Herkes altın konuşuyor. Ama altın fonu ne?
Burada kuyumcudan altın almazsınız. Havuzdan pay alırsınız.
Havuzdaki paranın büyük bölümü altına ve altına dayalı araçlara gider.
Altının TL fiyatı yükselirse payınızın değeri artabilir. Düşerse azalabilir.
Sıradaki bölümde hisse senedi fonunun içini açıyoruz.

## Bölüm 5: Hisse senedi fonu
Senaryo yazılacak.

## Bölüm 6: Katılım fonu ne? (yaklaşık 32 sn)
Adını duydunuz. Ama katılım fonu tam olarak ne?
Önce ne olmadığını söyleyelim: içinde faize dayalı araç bulunmaz.
Havuzdaki para kira sertifikası, katılma hesabı, altın ya da katılım ilkelerine uygun hisseler gibi araçlara gidebilir.
Yani katılım tek bir fon değil, bir ilke. Para piyasası fonunun da altın fonunun da katılım türü olabilir.
Değeri, içinde ne olduğuna göre artar veya azalır.
Sırada hangi fon olsun? Yorumlara yazın.

Her bölümde kapanıştan önceki sahnenin en altında: "Yatırım tavsiyesi değildir." Kapanış: düz zeminde yalnızca logo. Değerin değişebileceği veya riskin farklı olduğu bilgisi her bölümün anlatımında geçer.

## Açıklama metni (Bölüm 1)
Bir arkadaşınız "fon aldım" dediğinde başınızı sallayıp geçtiyseniz bu seri sizin için.

Her bölümde tek bir fonun içini açacağız. Bölüm 2: Fon çeşitleri.

Bu paylaşım bilgilendirme amacıyla hazırlanmıştır. Yatırım tavsiyesi değildir.

#YatırımFonu #FonNedir #Finansınİçinden #AhlatcıPortföy

## Uyum durumu
Tanımlar carousel için doğrulanan kaynaklara dayanır: `../2026-12-27-fon-nedir/metin.md`. Uyum editörü dört senaryoyu kontrol etti; yalnızca para piyasası bölümünde iki cümle düzeltme istedi, işlendi. Yeni Bölüm 2 ile Bölüm 1 kapanışı ayrıca kontrol edildi, tanımlar doğru bulundu; istenen ekran yazısı düzeltmesi işlendi. Bölüm 5 yazılmadı. Şirket uyumuna: yasal not son karede yeterli mi, seri için ek ibare gerekir mi? Bölüm 4'teki "büyük bölümü": III-52.1 md. 6/1-a-3 (en az %80).

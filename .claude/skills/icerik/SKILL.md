---
name: icerik
description: Tek brief'ten yayına hazır Ahlatcı Portföy Instagram paketi üretir (tasarım, açıklama metni, uyum notu). Kullanıcı post, carousel, story, Reels kapağı veya senaryosu istediğinde ya da mevcut bir içeriği revize ederken kullan.
argument-hint: "[konu veya brief]"
---
Brief: $ARGUMENTS

Revizyonsa yalnızca istenen dosyayı ve alanı değiştir, 4. adımdan devam et.

1. **Brief**: Eksikleri marka dosyalarından ve takvimden tamamla. Format yoksa carousel say. Brief zayıfsa daha güçlü bir açıyı `stratejist` ajanından iste ve kullanıcıya hangisini neden seçtiğini söyle.
2. **Metin**: `metin-yazari` ajanı. Sonucu `icerikler/YYYY-MM-DD-konu/metin.md` olarak kaydet.
3. **Metin uyumu**: `uyum-editoru` ajanı. DÜZELT veya DURDUR ise bulguları `metin-yazari` ajanına geri ver. En çok iki tur; hâlâ geçmiyorsa kullanıcıya götür.
4. **Tasarım**: `kreatif-direktor` ajanı. `tasarim.html` ve `cikti/*.png`.
5. **Son kontrol**: PNG'leri kendin aç ve bak. Sonra `uyum-editoru` ajanına görselleri kontrol ettir; sonucu `uyum.md` olarak kaydet.
6. **Teslim**: PNG'leri gönder, açıklama metnini yaz. Şirket uyumuna sorulacakları ve varsa "TASLAK" nedenini açıkça belirt.

Kameraya konuşan kişi çekimi varsa kurgu için `roportaj-reels-formati` becerisini kullan. Kullanıcı düzenlenebilir dosya isterse Canva'ya aktarmayı öner.

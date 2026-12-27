---
name: aylik-plan
description: Ahlatcı Portföy Instagram için aylık içerik takvimi hazırlar. Kullanıcı aylık plan, içerik takvimi veya gelecek ayın konularını istediğinde kullan.
argument-hint: "[ay] [özel gündem]"
---
İstek: $ARGUMENTS

1. Ay belirtilmemişse gelecek ayı al. `raporlar/` içinde rapor varsa öğrenimlerini kullan.
2. `stratejist` ajanına ayı, özel gündemi ve şu dengeyi ver: yaklaşık yarısı finansal okuryazarlık, dörtte biri düzenli seriler, kalanı fon anlatımı ve kurumsal güven. Varsayılan 12 içerik; mevcut Haftaya Bakış yayınları bu sayının dışındadır.
3. Gelen takvimi `uyum-editoru` ajanına konu ve açılış cümlesi düzeyinde kontrol ettir. DURDUR alan fikri değiştir.
4. `takvim/YYYY-MM.md` yaz: önce tek tablo (tarih, seri, konu, format, hedef metrik), sonra her içeriğin açılış cümlesi, görsel konsepti ve kapanışı.
5. Kullanıcıya en güçlü üç fikri nedenleriyle söyle ve hangisinin üretileceğini sor.

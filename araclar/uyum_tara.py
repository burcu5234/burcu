#!/usr/bin/env python3
"""Metin/HTML dosyasında riskli ifade arar. Kullanım: uyum_tara.py DOSYA...

Çıkış kodu: 0 temiz, 1 uyarı, 2 durdur. Anlamı değil kelimeyi görür; insan kontrolünün yerine geçmez.
"""
import html, re, sys

DURDUR = [
    ("D1", r"garanti(?!\s*(?:etmez|edilmez|edilemez|değil|vermez))(?!s\w*\s+(?:değil|yok|bulunma|olarak\s+(?:görülmez|yorumlanma)))"),
    ("D1", r"risksiz|sıfır risk|kesin (?:kazanç|getiri|kâr)|kaybetme(?:z|den)\b|kayıp yok"),
    ("D2", r"hemen (?:al|sat|yatır)|fırsat\w* kaçırma|şimdi (?:alın|satın|yatırım yap)|almanın tam zamanı"),
]
UYARI = [
    ("U2", r"kazandır|birikim\w* (?:\w+ ){0,3}(?:çalış|değerlendirsin)|değerine değer|paranız\w* çalış"),
    ("U3", r"\ben (?:iyi|güvenilir|güvenli|kârlı|çok kazan)|\blider|bir numara|rakipsiz"),
    ("U7", r"!"),
]
KODLAR = r"\b(PTP|PK1|LTL|HFO|HAI|LAK|HDD|BS1)\b"


def kucult(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def duz_metin(s, html_mi):
    if html_mi:
        s = re.sub(r"<!--.*?-->|<(style|script|svg)\b.*?</\1>", " ", s, flags=re.S | re.I)
        s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", s)


def tara(metin):
    """[(seviye, kural, açıklama)] döndürür."""
    k, bulgu = kucult(metin), []
    for seviye, liste in (("DURDUR", DURDUR), ("UYARI", UYARI)):
        for kural, desen in liste:
            for m in re.finditer(desen, k):
                bulgu.append((seviye, kural, "…" + metin[max(0, m.start() - 25):m.end() + 25].strip() + "…"))
    oran = re.search(r"(?:%\s*\d|\d\s*%|yüzde \d)", k)
    if oran and not re.search(r"kaynak\s*:|verilerinden", k):
        bulgu.append(("DURDUR", "D3", "Oran var, kaynak yok"))
    if oran and "getiri" in k and not re.search(r"geçmiş (?:getiri|performans)\w*.{0,60}(?:garanti|gösterge)", k):
        bulgu.append(("DURDUR", "D4", "Getiri var, geçmiş getiri uyarısı yok"))
    kodlar = set(re.findall(KODLAR, metin))
    if "BS1" in kodlar or "serbest (tl) fon" in k:
        if "nitelikli yatırımcı" not in k:
            bulgu.append(("DURDUR", "D5", "Serbest fon var, nitelikli yatırımcı bilgisi yok"))
    if "yatırım tavsiyesi değildir" not in k:
        bulgu.append(("UYARI", "U1", "“Yatırım tavsiyesi değildir.” yok"))
    return bulgu


def main(yollar):
    if not yollar:
        print(__doc__); return 64
    sonuc = 0
    for yol in yollar:
        with open(yol, encoding="utf-8") as f:
            bulgu = tara(duz_metin(f.read(), yol.endswith((".html", ".htm"))))
        print(f"{yol}: {'temiz' if not bulgu else f'{len(bulgu)} bulgu'}")
        for seviye, kural, aciklama in bulgu:
            print(f"  {seviye:6} {kural}  {aciklama}")
            sonuc = max(sonuc, 2 if seviye == "DURDUR" else 1)
    return sonuc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

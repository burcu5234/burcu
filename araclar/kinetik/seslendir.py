#!/usr/bin/env python3
"""Onaylı metni Gemini ile ücretsiz seslendirir ve okunanı metinle karşılaştırır.

Kullanım: python3 seslendir.py metin.txt ses.mp3 [SES=Achernar] [HIZ=1.06]
Çıkış kodu 0: okunan metin aynı. 2: fark var ya da kontrol yapılamadı, dinlemeden kullanma.
3: ücretsiz kota dolu. 4: anahtar yok ya da geçersiz. 1: diğer hatalar.
Anahtar koda yazılmaz: ortamın Network secrets kaydından (x-goog-api-key) ya da GEMINI_API_KEY'den gelir.
"""
import base64, difflib, json, os, re, subprocess, sys, tempfile, urllib.error, urllib.request

KOK = "https://generativelanguage.googleapis.com/v1beta/models/"
SES_MODEL = "gemini-3.8-flash-tts"
YAZI_MODEL = "gemini-3.5-flash-lite"
TARIF = ("Aşağıdaki metni doğal İstanbul Türkçesiyle, bir arkadaşına anlatır gibi "
         "sakin ve sıcak oku. Reklam sesi yapma, acele etme:\n\n")


class Hata(Exception):
    def __init__(self, kod, mesaj):
        super().__init__(mesaj)
        self.kod = kod


def iste(model, govde, sure):
    r = urllib.request.Request(KOK + model + ":generateContent", json.dumps(govde).encode(), {
        "Content-Type": "application/json",
        "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy-injected")})
    try:
        with urllib.request.urlopen(r, timeout=sure) as y:
            return json.load(y)["candidates"][0]["content"]["parts"]
    except urllib.error.HTTPError as e:
        raise Hata(e.code, f"{model}: HTTP {e.code} {e.read().decode()[:300]}")


def kelimeler(s):
    return re.findall(r"\w+", s.replace("I", "ı").replace("İ", "i").lower())


def main():
    metin = open(sys.argv[1], encoding="utf-8").read().strip()
    cikti = sys.argv[2]
    ses = sys.argv[3] if len(sys.argv) > 3 else "Achernar"
    hiz = float(sys.argv[4]) if len(sys.argv) > 4 else 1.06

    p = iste(SES_MODEL, {
        "contents": [{"parts": [{"text": TARIF + metin}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
            "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": ses}}}}}, 100)[0]["inlineData"]
    ham = base64.b64decode(p["data"])
    with tempfile.NamedTemporaryFile() as f:
        f.write(ham); f.flush()
        giris = [] if ham[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1"]
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *giris, "-i", f.name, "-af",
                        f"atempo={hiz},loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "192k", cikti], check=True)
    print(f"Yazıldı: {cikti} ({ses}, {hiz}x)")

    try:
        veri = base64.b64encode(open(cikti, "rb").read()).decode()
        okunan = "".join(x.get("text", "") for x in iste(YAZI_MODEL, {"contents": [{"parts": [
            {"text": "Bu kaydı baştan sona kelimesi kelimesine yazıya dök. Yalnızca metni ver."},
            {"inlineData": {"mimeType": "audio/mp3", "data": veri}}]}]}, 40))
    except Exception as e:
        print("KONTROL YAPILAMADI:", e); sys.exit(2)
    a, b = kelimeler(metin), kelimeler(okunan)
    fark = [(" ".join(a[i:j]), " ".join(b[k:l])) for t, i, j, k, l in
            difflib.SequenceMatcher(None, a, b, False).get_opcodes() if t != "equal"]
    if fark:
        for x, y in fark: print(f"FARK  metin: [{x}]  okunan: [{y}]")
        sys.exit(2)
    print(f"Kontrol: {len(a)} kelimenin tamamı aynı")


if __name__ == "__main__":
    try:
        main()
    except Hata as e:
        print(e)
        anahtar = e.kod in (401, 403) or "API key" in str(e)
        sys.exit(3 if e.kod == 429 else 4 if anahtar else 1)

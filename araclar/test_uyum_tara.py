import unittest
from uyum_tara import tara, duz_metin

SON = " Yatırım tavsiyesi değildir."
def kurallar(m): return {k for _, k, _ in tara(m)}

class Uyum(unittest.TestCase):
    def test_temiz(self): self.assertEqual(tara("Fonun adını okuyun." + SON), [])
    def test_garanti(self):
        self.assertIn("D1", kurallar("GETİRİ GARANTİSİ sunar." + SON))
        self.assertIn("D1", kurallar("RİSKSİZ yatırım." + SON))
    def test_garanti_olumsuz(self):
        self.assertEqual(tara("Geçmiş getiriler gelecek dönem getirilerini garanti etmez." + SON), [])
        self.assertEqual(tara("Getiri garantisi değildir, getiri garantisi yoktur." + SON), [])
    def test_yonlendirme(self): self.assertIn("D2", kurallar("Fırsatı kaçırmayın." + SON))
    def test_kaynaksiz_oran(self): self.assertEqual(kurallar("Getiri %10,90" + SON), {"D3", "D4"})
    def test_kaynakli_oran(self):
        self.assertEqual(tara("Getiri %0,30. Kaynak: TEFAS. Geçmiş getiriler gelecek dönem getirilerini garanti etmez." + SON), [])
    def test_serbest_fon(self):
        self.assertIn("D5", kurallar("BS1 ile tanışın." + SON))
        self.assertNotIn("D5", kurallar("BS1 yalnızca nitelikli yatırımcılara satılır." + SON))
    def test_vaat_dili(self): self.assertIn("U2", kurallar("PTP birikimlerinizi değerlendirsin" + SON))
    def test_ibare_yok(self): self.assertEqual(kurallar("Merhaba."), {"U1"})
    def test_html(self): self.assertEqual(duz_metin("<style>a{width:50%}</style><b>Fon</b>&amp;ad", True).strip(), "Fon &ad")

if __name__ == "__main__": unittest.main()

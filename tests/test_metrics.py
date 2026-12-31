import unittest
import pandas as pd

from main import grup_sonuclarini_hesapla, adalet_ozeti_olustur


class TestAdaletAnalizi(unittest.TestCase):

    def setUp(self):
        self.gercek = pd.Series([0, 0, 1, 1, 0, 1, 0, 1])
        self.tahmin = pd.Series([0, 1, 0, 1, 0, 0, 1, 1])
        self.gruplar = pd.Series(["A", "A", "A", "A", "B", "B", "B", "B"])

    def test_grup_sayisi(self):
        sonuc = grup_sonuclarini_hesapla(
            self.gercek, self.tahmin, self.gruplar, "Test"
        )
        self.assertEqual(len(sonuc), 2)

    def test_hata_oranlari(self):
        sonuc = grup_sonuclarini_hesapla(
            self.gercek, self.tahmin, self.gruplar, "Test"
        )
        for grup in sonuc:
            self.assertAlmostEqual(grup["fpr"], 0.5)
            self.assertAlmostEqual(grup["fnr"], 0.5)
            self.assertAlmostEqual(grup["dogruluk"], 0.5)

    def test_adalet_ozeti(self):
        sonuc = grup_sonuclarini_hesapla(
            self.gercek, self.tahmin, self.gruplar, "Test"
        )
        ozet = adalet_ozeti_olustur(pd.DataFrame(sonuc))
        self.assertEqual(len(ozet), 3)
        self.assertTrue(
            (ozet["gruplar_arasi_fark"] == 0).all()
        )


if __name__ == "__main__":
    unittest.main()

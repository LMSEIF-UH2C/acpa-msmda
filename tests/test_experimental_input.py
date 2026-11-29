import unittest
from acpa_msmda.experimental_input import propose

class TestCombineInput(unittest.TestCase):
    def test_french_explicit(self):
        p=propose("Relais, 35 élèves, démontrer, chronométrer et donner un feedback, un seul smartphone, sans Internet et sans budget.")
        self.assertEqual(p["functions"],["F04","F06","F07"])
        self.assertEqual((p["budget"],p["devices"],p["offline"]),(0,1,True))
        self.assertEqual(p["shared"]["class_size"],35)
    def test_english(self):
        p=propose("Relay, demonstrate, measure and give feedback, 2 smartphones, no Internet, budget 50 MAD")
        self.assertEqual(p["functions"],["F04","F06","F07"])
        self.assertEqual((p["budget"],p["devices"],p["offline"]),(50,2,True))
    def test_arabic(self):
        p=propose("شرح وقياس والتغذية الراجعة")
        self.assertIn("F04",p["functions"])
        self.assertIn("F06",p["functions"])
        self.assertIsNone(p["budget"])
    def test_unknown_is_not_zero(self):
        p=propose("Relais, 35 élèves, budget limité")
        self.assertEqual(p["functions"],[])
        self.assertIsNone(p["budget"])
        self.assertIsNone(p["devices"])
        self.assertIsNone(p["offline"])
    def test_ambiguous(self):
        p=propose("Budget entre 10 DH et 50 DH, 1 smartphone ou 3 smartphones, connexion instable")
        self.assertIsNone(p["budget"])
        self.assertIsNone(p["devices"])
        self.assertIsNone(p["offline"])
    def test_decimal_not_truncated(self):
        self.assertIsNone(propose("Budget 10.5 DH")["budget"])

    def test_range_devices(self):
        self.assertIsNone(propose("1-3 smartphones")["devices"])

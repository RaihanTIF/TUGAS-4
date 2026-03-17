import unittest

class calculator:
    def tambah(self, a, b):
        return a + b    
    def kurang(self, a, b): 
        return a - b    
    def kali(self, a, b):  
        return a * b
    def bagi(self, a, b):
        if b == 0:
            raise ValueError("Tidak bisa membagi dengan nol.")
        return a / b
    def pangkat(self, a, b):
        return a ** b
    def akar(self, a):
        if a < 0:
            raise ValueError("Tidak bisa menghitung akar dari bilangan negatif.")
        return a ** 0.5     
    def hasil_bagi(self, a, b):
        return a % b
    def kuadrat(self, a):
        return a ** 2

class testcalculator(unittest.TestCase):
    def setUp(self):
        self.calc = calculator()
    
    def test_tambah(self):
        self.assertEqual(self.calc.tambah(10, 3), 13)
    def test_kurang(self):
        self.assertEqual(self.calc.kurang(4, 3), 1)
    def test_kali(self):
        self.assertEqual(self.calc.kali(5, 3), 15)
    def test_bagi(self):
        self.assertEqual(self.calc.bagi(10, 2), 5)
    def test_pangkat(self):
        self.assertEqual(self.calc.pangkat(2, 3), 8)       
    def test_akar(self):
        self.assertEqual(self.calc.akar(16), 4)        
    def test_hasil_bagi(self):
        self.assertEqual(self.calc.hasil_bagi(10, 3), 1)
    def test_kuadrat(self):
        self.assertEqual(self.calc.kuadrat(5), 25) 
        
if __name__ == "__main__":
    unittest.main()
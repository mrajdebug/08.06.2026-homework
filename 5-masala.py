import os
import math  # Kvadrat ildiz (sqrt) funksiyasi uchun kerak

os.system("cls" if os.name == "nt" else "clear")

class Uchburchak:
    def __init__(self, a, b, c):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)

    def perimetr(self):
        return self.a + self.b + self.c

    def maydon(self):        
        p = self.perimetr() / 2        
        s = math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))
        return s
        

uchburchak = Uchburchak(3, 4, 5)

print("--- Uchburchak Natijalari ---")
print(f"Perimetr: {uchburchak.perimetr()}")
print(f"Maydon: {uchburchak.maydon()}")
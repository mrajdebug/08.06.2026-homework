import os
os.system ("cls")

class Mahsulot:
    def __init__(self, n, c, m):
        self.nom = str(n)
        self.narx = float(c)
        self.miqdor = int(m)

    def sotib_ol(self, sotish):
        if sotish <= self.miqdor:
            self.miqdor -= sotish
            print("Miqdor kamaytirildi!")
        else:
            print("Miqdordan oshdi!")

    def qolgan_miqdor(self):
        print(f"Qolgan miqdor: {self.miqdor}")

mahsulot = Mahsulot(input("Nom >>> "), float(input("Narx >>> ")), int(input("Miqdor >>> ")))
s1 = int(input("Miqdorni kamaytiramizmi? (1/2) "))
if s1 == 1:
    mahsulot.sotib_ol(int(input("Nechta kamaytiramiz >>> ")))
else:
    print("Foydalanganingiz uchun rahmat!")
print("\n---------------------\n")
mahsulot.qolgan_miqdor()

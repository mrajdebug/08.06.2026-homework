import os
os.system ("cls")

class Kitob:
    def __init__(self, n, m, s):
        self.nomi = str(n)
        self.muallif = str(m)
        self.sahifa = int(s)

    def qisqacha(self):
        print(f"{self.muallif}, {self.nomi}, {self.sahifa}")

    def katta_kitobmi(self):
        if self.sahifa > 300:
            return True
        else:
            return False
        
kitob = Kitob(input("Nomi >>> "), input("Muallif >>> "), int(input("Nechta sahifa >>> ")))
kitob.qisqacha()
kitob.katta_kitobmi()
print("Katta kitobmi?:", kitob.katta_kitobmi())

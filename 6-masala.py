import os
os.system ("cls")

class Kurs:
    def __init__(self, n, d):
        self.nomi = str(n)
        self.davomiyligi = int(d)
        self.talabalar = []

    def talaba_qoshish(self, ism: str):
        self.talabalar.append(ism)
        print(f"{ism} listga muvaffaqiyatli qo'shildi")
    def talabalar_soni(self):
        return len(self.talabalar)
    
kurs = Kurs(input("Nomi >>> "), int(input("Kurs davomiligi >>> ")))
print("\n-------------------------------------\n")

s1 = int(input("Nechta talaba qo`shamiza? >>> "))

for i in range(s1):
    ism_kiritish = input(f"{i+1} - talabaning ismi: ")
    kurs.talaba_qoshish(ism_kiritish)

print(f"Talabalar ro'yxati: {kurs.talabalar}")
print(f"Talabalar soni: {kurs.talabalar_soni()}")

    

import os
os.system ("cls")

class Kutubxona:
    def __init__(self, n, m):
        self.nomi = str(n)
        self.muallif = str(m)
        self.kitoblar = []

    def kitob_qoshish(self, ism: str):
        self.kitoblar.append(ism)
        print(f"{ism} kitob listga muvaffaqiyatli qo`shildi")
    def kitob_qidirish(self, nom):
        if nom in self.kitoblar:
            print(f"Kitobning nomi: {nom}")
        else:
            print("Bunday kitob listda yo`q")

kutub = Kutubxona(input("Kitob nomi >>> "), input("Muallif >>> "))
print("\n -------------------- \n")
s1 = int(input("Nechta kitob qo`shamiz >>> "))
for i in range(s1):
    kitob_kiritish = input(f"{i+1} - kitobning nomi: ")
    kutub.kitob_qoshish(kitob_kiritish)
kutub.kitob_qidirish(input("Qaysi kitobni topmoqchisiz >>> "))



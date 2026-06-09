import os
os.system ('cls')

class Avtomobil:
    def __init__(self, m, y, t):
        self.model = str(m)
        self.yil = int(y)
        self.tezlik = int(t)
    def tezlashtir(self, tezlashtirish):
        self.tezlik += tezlashtirish
        print(f"Tezlashtirildi: {tezlashtirish} ga")
        print(f"Yangi tezlik: {self.tezlik}")

    def sekinlashtir(self, sekinlashtirish):
        if sekinlashtirish <= self.tezlik:
            self.tezlik -= sekinlashtirish
            print(f"Sekinlashdi: {sekinlashtirish} ga")
            print(f"Yangi tezlik: {self.tezlik}")
        else:
            print("Quyidagi tezlikdan ortig`ini kamaytirolmaysiz!!!")

    def info(self):
        print(f"{self.model}, {self.yil}, {self.tezlik}")

avto = Avtomobil(input("Model >>> "), int(input("Yil >>> ")), int(input("Tezlik >>> ")))
avto.info()
print("\nTezlashtirish - 1")
print("\nSekinlashtirish - 2")
s1 = int(input("Qaysi amalni bajarmoqchisiz? (1/2) "))
if s1 == 1:
    avto.tezlashtir(int(input("Nechi tezlikka oshirmoqchisiz? >>> ")))
elif s1 == 2:
    avto.sekinlashtir(int(input("nechi tezlikka sekinlashtirmoqchisiz? >>> ")))
else:
    print("Faqat 1 yoki 2 ni tanlashingiz mumkin!")
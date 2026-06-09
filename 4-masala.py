import os
os.system ("cls")

class BankHisob:
    def __init__(self, i, b):
        self.ism = str(i)
        self.balans = float(b)

    def deposit(self, oshirish):
        self.balans += oshirish
        print(f"Oshirildi: {oshirish} ga")
        print(f"Yangi balans {self.balans}")

    def yechib_ol(self, yechish):
        if yechish <= self.balans:
            self.balans -= yechish
            print(f"Yechildi: {yechish} ga")
            print(f"Yangi balans {self.balans}")
        else:
            print("Balansda yetarli mablag` yo`q")

    def hisob(self):
        print(f"Ism: {self.ism}, Balans: {self.balans}")

bank = BankHisob(input("Ism >>> "), float(input("Balans >>> ")))

while True:
    bank.hisob()
    print("1 - Pul oshirish")
    print("\n-------------------\n")
    print("2 - Pul yechish")
    print("\n-------------------\n")
    print("0 - dasturni yakunlash")
    s1 = int(input("Qaysi amalni bajarmoqchisiz? (1/2) "))

    if s1 == 1:
        bank.deposit(float(input("Necha pul oshirmoqchisiz? >>> ")))
    elif s1 == 2:
        bank.yechib_ol(float(input("Necha pul yechmoqchisiz? >>> ")))
    elif s1 == 0:
        print("Foydalanganingiz uchun rahmat!!!")
        break 
    else:
        print("\n-------------------\n")
        print("Faqat 1 yoki 2 ni tanlang!!!")
    
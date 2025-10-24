#1
# class Hisob:
#     def __init__(self,balans=0):
#         self._balans=balans
#     def depozit(self,s):
#         if s>0: self._balans+=s
#     def korish(self):
#         print("Balans",self._balans)
#
# h=Hisob(100);h.depozit(10);h.korish()
# h=Hisob(100);h.depozit(100);h.korish()

#2
# class BankKarta:
#     def __init__(self,pin):
#         self._pin=pin
#     @property
#     def pin(self):
#         return "****"
#     def tekshir(self,kiritildi):
#         print("OK" if kiritildi==self._pin else "Xato")
#
# k=BankKarta("1234")
# print(k.pin)
# k.tekshir("1234")

#3
# class Mahsulot:
#     def __init__(self,narx):
#         self._narx=None
#         self._narx=narx
#     @property
#     def narx(self):return self._narx
#     @narx.setter
#     def narx(self,v):
#         if v <0: raise ValueError("Narx manfiy bo'la olmaydi")
#         self._narx=v
#
# m=Mahsulot(5000);m.narx=6000;print(m.narx)

#4
# class Hayvon:
#     def ovoz(self):print("???")
# class it(Hayvon):
#     def ovoz(self):print("Vov!")
# it().ovoz()

#NAMUNAVIY YECHIM
class Xodim:
    def __init__(self,ism,oylik):
        self.ism=ism
        self._oylik=oylik
    def info(self):
        return f"{self.ism}:{self._oylik} so'm "

class Dasturchi (Xodim):
    def __init__(self,ism,oylik,til):
        super().__init__(ism,oylik)
        self.til=til
    def bonus(self,foiz):
        self._oylik=int(self._oylik * (1+foiz/100))
    def info(self):
        return f"{self.ism} ---Dasturchi ({self.ism}):{self._oylik}so'm"

class Dizayner (Xodim):
    def __init__(self,ism,oylik,turi):
        super().__init__(ism,oylik)
        self.turi=turi
    def bonus(self,foiz):
        self._oylik=int(self._oylik * (1+foiz/100))
    def info(self):
        return f"{self.ism} ---Dizayner ({self.turi}):{self._oylik}so'm"
class Kadrlar:
    def __init__(self):
            self.xodimlar=[]
    def qoshish(self,xodim:Xodim):
            self.xodimlar.append(xodim)
    def hisobot(self):
        print("===Xodimlar hisobot(polimorfizm)===")
        for x in self.xodimlar:
            print(x.info())

    #ishlash
# k=Kadrlar()
# d1=Dasturchi("Aziza",8000_000,"Python")
# d2=Dasturchi("Javohir",9000_000,"Java")
# z1=Dizayner("Madina",7000_000,"UI/UX")
#
# d1.bonus(10)
# z1.bonus(5)
#
# k.qoshish(d1); k.qoshish(d2); k.qoshish(z1)
# k.hisobot()
# son=int(input("son"))
# print(f"{son:,}".replace(","," "))


#1 Doira class
# import math
# class Doira:
#     def __init__(self,radius):
#         self.radius=radius
#
#     def yuza(self):
#         return math.pi * self.radius ** 2
#
# d=Doira(5)
# print("Doira yuzi:",d.yuza())


#6 Bank hisob class
# class BankHisob:
#     def __init__(self,ism,balans=0):
#         self.ism=ism
#         self.balans=balans
#
#     def deposit(self,summa):
#         self.balans+=summa
#
#     def yechish(self,summa):
#         if summa <=self.balans:
#             self.balans-=summa
#         else:
#            print("Balans yetarli emas!")
#
# hisob=BankHisob("Jasur",100)
# hisob.deposit(50)
# hisob.yechish(120)
# print("Balans:",hisob.balans)


#7 Mijoz class
# class Mijoz:
#     def __init__(self,ism,familiya,email):
#         self.ism=ism
#         self.familiya=familiya
#         self.email=email
#     def full_name(self):
#         return f"{self.ism}{self.familiya}"
# m1=Mijoz("Hasan","Karimov","hasan@example.com")
# print("Toliq ism:",m1.full_name())

#8 Film class
# class Film:
#     def __init__(self,nom,janr,reyting):
#         self.nom=nom
#         self.janr=janr
#         self.reyting=reyting
#     def update_rating(self,yangi_reyting):
#
#      self.reyting=yangi_reyting
#
# f=Film("Inception","Fantastik",8.8)
# f.update_rating(9.0)
# print(f"{f.nom}yangi reyting",f.reyting).


#9 Ishchi class
# class Ishchi:
#     def __init__(self,ism,lavozim,oylik):
#         self.ism=ism
#         self.lavozim=lavozim
#         self.oylik=oylik
#
#     def maosh_oshirish(self,foiz):
#         self.oylik *=(1+foiz/100)
#
# ishchi=Ishchi("dilshod","dasturchi",500)
# ishchi.maosh_oshirish(25)
# print(f"{ishchi.ism}ning yangi oyligi:",ishchi.oylik)


#10 [[ Dokon class ]]

class Dokon:
    def __init__(self):
        self.mahsulotlar=[]

    def qoshish(self,mahsulot):
        self.mahsulotlar.append(mahsulot)

    def olish(self,mahsulot):
        if mahsulot in self.mahsulotlar:
            self.mahsulotlar.remove(mahsulot)

    def royxat(self):
        print("Do'kondagi mahsulotlar:",self.mahsulotlar)


d=Dokon()
d.qoshish("non")
d.qoshish("sut")
d.royxat()
d.olish("non")
d.royxat()
























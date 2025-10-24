from email.contentmanager import raw_data_manager
from idlelib.colorizer import matched_named_groups

# for son in range(1,101):
#     print(son, "ning kv ",son**2, "ga teng")


# ovqatlar=["manti","osh","chuchvara"]
#
# for t in ovqatlar:
#     print("bu", t, "taom mazzali")
#
# ism="Diyorbek"
# for h in ism:
#     print(h)
#
# ismlar=["Diyor","Sarvar","ali"]
# for ism in ismlar:
# #     print("salom",ism)
#
# for harf in "Python":
#     print(harf)

# sonlar=[3,7,1,4]
# yigndi=0
# for son in sonlar:
#     yigndi+=son
# print("yigindi:",yigndi)
#
# for i in range(1,51):
#     print(i,"Salom\n",i,"Alik")

#
# for i in  range(1,21):
#     if i % 2 == 0:
#         print(i)
#
#  yigindi=0
#  for i in range(1,51,2):
#      yigindi+=i
#      print("Toq sonlar yigindisi:",yigindi)



# matn="salom"
# for i in range(len(matn)):
#     print(f"{i}-harf:{matn[i]}")


# for i in range(10,0,-1):
#     print(i)

#topshiriqlar
#1
# for i in range(1,101):
#     print(999)


#2
# for i in range(1,101):
#     if i % 2==0:           2ga teng
#         print(i)
#3
# for i in range(1,101):
#     if i % 2!=0:            2ga teng bolmagan
#         print(i)
#4
# for i in ("salom"):
#     print(i.upper(),end=" ")
#5
# sonlar=[4,8,12,2]
# kopaytma=0
# for son in sonlar:
#     kopaytma+=son
#     print("kopaytma:",kopaytma)

#6
# sonlar=[] #bosh royxat
# for i in range(1,6): #1 dan 5 gacha sonlarni chiqarish va 5 marta takrorlash
#     son=input(f"{i}-Son:") # son kiritishni sorayapdi
#     sonlar.append(son) # bosh royxatga sikl aylanganda sonlarni qohshdi
# print(sonlar)

#7
# for i in range(1,11):
#     print(i**2)
#8
# for i in range(1,11):
#     if  i % 3==0:
#         print(i)

#9
# for i in range(1,6):
#     print(str(i)*i)
#
#
# for i in range(1,6):
#     print("i"*i)
# mevalar=["nok","olma","uzum","limon","shaftoli","banan","kivi"]
# for m in mevalar:
#     if len(m)>4:  #
#
#         print(m)

# x=0
# while x <=5:
#     print(x)
#     x+=1
# break ishlatish
# for i in range(10):
#     if i == 5:
#         break
#     print(i)

# continue  ishlatish.
# for i in range(5):
#     if i==2:
#         continue
#     print(i)


# pass ishlatish.
# for i in range(3):
#    pass #Kod keyin yoziladi

# 1.0 dan 4gacha chiqarish
# for i in range(5):
#    print(i)

# 2.1 dan 5 gacha chiqarish
# for i in range(1,6):
#    print(i)

#3juft sonlarni chiqarish
# for i in range(0,11,2):
#    print(i)

#4list elementlarini chiqarish
# ranglar=["qizil","yashil","kok"]
# # for rang in ranglar:
# #    print(rang)

#5 while bilan 1 dan 5 gacha chiqarish
# x=1
# while x <=5:
#     print(x)
#     x+=1

#6 break bilan toxtatish
# for i in range(10):
#     if i==7:
#         break
#     print(i)

#7 continue bilan 3ni otkazib yuborish
# for i in range(5):
#     if i==3:
#         continue
#     print(i)

#8 String harflari chiqarish
# for harf in "Python":
#     print(harf)

#9 while bilan teskari sanash
# x=5
# while x > 0:
#     print(x)
#     x-=1

#10 pass ishlatish
# for i in range(3):
#     pass


#1.1 dan 5 gacha sanash
# x=1
# while x <=5:
#     print(x)
#     x+=1

#2.5 dan 1 gacha teskari sanash
# x=0
#
# while x > 0:
#     print(x)
#     x-=2

#3 juft sonlarni chiqazrish (0-10)
# x=0
# while x < 10:
#     print(x)
#     x+=2

#4 Toq sonlarni chiqarish (1-9)
# x=1
# while x <10:
#     print(x)
#     x+=2

#5 Foydalanuvchidagi 'stop'deb yozmaguncha matn qabul qilish
# matn=""
# while matn != "stop":
#     matn=input("matnni kiriting: ")
#     print(matn)

#6. 1 dan 100gacha yig'indi hisoblash
# x=1
# yigindi=0
# while x <=100:
#     yigindi+=1
#     x+=1
# print("yigindi:",yigindi)

#7 Parol notogri bo'lmaguncha so'rash
# parol=""
# while parol !="1234":
#     parol=input("parolni kiriting:")
# print("kirish muvaffaqiyatli:")

#8 break bilan siklni toxtatish
# x=0
# while True:
#     print(x)
#     x+=1
#     if x ==5:
#         break

#9 continue bilan faqat juft sonlarni chiqarish
# x=0
# while x < 10:
#     x+=1
#     if x % 2 !=0:
#         continue
#     print(x)

#10 pass ishlatish (kelajakda kod yozish uchun bosh joy )
# x=0
# while x < 3:
#     pass  #Bu joy hozircha bosh
#     x+=1
#

#MASHQLAR
#1 for bilan 1 dan 10gacha  sonlarni chiqarish

# for i in range(1,11):
#     print(i,end=" ")
#2
# for i in range(1,51):
#     if i % 2 != 0:
#         print(i)

#3
# x=1
# while True:
#     print(x)
#     x+=1
#     if x==11:
#         break

#4

#5
# x=0
# while True:
#     print(x)
#     x+=1
#     if x==5:
#         break

#6
# x=0
# while True:
#     print(x)
#     x+=1
#     if x==4:
#         continue

#7
# Davlat="O'zbekiston"
# # for i in Davlat:
# #     print(i,end=" ")

#8
# x=0
# while True:
#     print(1,11)
#     x+=1
#     if x % 2 = 0:

#9
# y=0
# for i in range(1,21):
#    y=y+i   #y+=i
#
# print(y)
#10
# x=0
# while x <3:
#     pass
#     x+=1

# MUSTAQIL MASHQLAR

#1
# son=1
# while son<=10:
#     print(son,end=", ")
#     son=son+1

#2
# son=10
# while son>=1:
#     print(son,end=", ")
#     son=son-1

# #3
# son=0
# while son<=20:
#     print(son,end=", ")
#     son+=2

#4
# son=1
# while son<=19:
#     print(son,end=" ,")
#     son+=3

#5
# son=1
# y=0
# while son<=9:
#     y=y+son
#     son += 1
# print(y)

#6
# matn=""
# while matn != "stop":
#     matn=input("matn kiriting('stop'tugatish):")
#     print("siz kiritdingizz;:",matn)

#7


















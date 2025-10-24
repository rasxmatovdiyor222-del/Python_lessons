# Lamda
#1
# kv=lambda x:x**2
# print(kv(2))
# #2 2 paramtrli lambda
# y=lambda a,b:a+b
# print(y(5,78))
#3 lambda va if shart
# katta_son=lambda x,y:x if x>y else y
# print(katta_son(34,55))

#4 filter() bilan lambda
# sonlar=[1,2,3,4,5,6,]
# toq_sonlar=list(filter(lambda x:x %2!=0, sonlar))

#5 map bilan lambda
# kv=list(map(lambda x:x**2,sonlar))
# print(kv)

# #6 sored() bilan lambda
# talabalar=[("ali",85),("Hasan",92),("Aziza",78)]
# tartiblangan=sorted(talabalar,key=lambda  x:x[1], reverse=True)
# print(tartiblangan)


# 10 T A   A M A L I Y   K O D  ↡ ↡ ↡ ↡
#1 SONNI 3GA KOPAYTIRISH
# uchga=lambda x:x*3
# print(uchga(4))

#2Uchta sonning yigindisi
# sum3=lambda a,b,c:a+b+c
# print(sum3(1,2,3))

#3 Juft sonmi?
# juftmi=lambda x:x % 2 == 0
# print(juftmi(10))

#4 Katrta sonni topsh
# katta=lambda a,b: a if a>b else b
# print(katta(15,3))

#5 filter bilan juftlar
# n=[1,2,3,4,5,6]
# j=list(filter(lambda x:x % 2 == 0,n))
# print(j)

#6 map bilan kublar
# k=list(map(lambda x:x %2 == 0,nums))
# print(k)

#7 sored bilan uzunlik boyicha tartiblash

# s=["Pyhon","c","JavaScrip","go"]
# t=sorted(s,key=lambda s:len(s))
#
# print(t)

#8 lambda va if else bilan musbat/manfiy rekshirish

# m=["salom","Python","kod"]
# u=list(map(lambda s:len(s),m))
# print(u)

#9 MAP BILAN UZUNLIKNI TOPISH
# m=["salom","Python","kod"]
# u=list(map(lambda s:len(s),m))
# print(u)

#10 sorted bilan bal boyicha tartiblash
# b=[("ali",90),("Aziza",75),("Hasan",88)]
# t2=sorted(b,key=lambda x:x[1])
# print(t2)

# M A S H Q L A R
#1
# kv=list(map(lambda x:x**2))
# print(kv)

#2
# sum2=lambda a,b:a*b
# print(sum2(2,2))

#3
# musbat=lambda x:"Musbat" if x > 0 else "Manfiy"
# print(musbat(-7))

#4














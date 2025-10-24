# def yigindi(*a):
#     jami=0
#     for son in a:
#         # jami+=son
#         jami=jami+son
#     print(jami)
#
#
# yigindi(656,565,)
from email.policy import default


# def min_max(*sonlar):
#     return min(sonlar),max(sonlar)
#
#
# print(min_max(8,8,85,7,5,4))

#5
# def kitob_info(**kwargs):
#     print(f"Kitob:{kwargs.get('nomi','Nomalum')}")
#     print(f"Muallif:{kwargs.get('Muallif','Nomalum')}")
#     print(f"Yil:{kwargs.get('yil','Nomalum')}")
#
#
#
# kitob_info(nomi="Python Asoslari",muallif="hasan",yil=2025)

# A M A L I Y ||| K O D L A R

#1
# def yigindi(*sonlar):
#     return sum(sonlar)
# print(yigindi(2,3,4))

#2
# def kopaytma(*sonlar):
#     natija=1
#     for s in sonlar:
#         natija*=s
#     return natija
# print(kopaytma(2,3,4))

#3
# def user_info(**malumotlar):
#     for k,v in malumotlar.items():
#         print(f"{k}:{v}")
#     user_info(ism="Ali",yosh=30)

#4
# def eng_katta(*sonlar):
#     return min(sonlar)
#
# print(eng_katta(5,6,9,2797,4,55,66,1995))

#5
# def eng_kichik(*sonlar):
#     return min(sonlar)
# print(eng_kichik(788,2,1))

#6
# def car_info(**kwargs):
#     print(f"{kwargs.get('model')}") ({kwargs.get('yil')})
# car_info(model="tesla",yil=2023)
#7
# def uzunlik(*matnlar):
#     for m in matnlar:
#         print(m,"→", len(m))
# uzunlik("sdfhkjsd","jdfskdj","erw")

#8
# def find_user(**kwargs):
#     if kwargs.get("yosh",0)>18:
#         print("kattalar")
#     else:
#         print('bolalar')
#     find_user(ism="Aziza",yosh=20)
#
# print(46,77,12)


#9
# def ortacha(*sonlar):
#     return sum(sonlar) / len(sonlar)
# print(ortacha(10,20,30))

#10
# def show_data(*args,**kwargs):
#     print("Args:",args)
#     print("Kwargs:",kwargs)
# show_data(1,2,3, ism="hasan",shahar="Denov")

#
 #1
# def yigindi(*nums):
#     y=0
#     for s in nums:
#        y=y+s # y*=s
#     return y
#
# print(yigindi(45,78))def yigindi(*nums):
#2
# def kopaytma(*numbers):
#     k=1
#     for s in numbers:
#         k=k*s
#     return k
#
# print(kopaytma(6,7))

#3
# def uzunlik(*matnlar):
#     for m in matnlar:
#         print(m,"→",len(m))
# uzunlik("Diyorbek","Raxmatov","Rustamovich")

#4
# def eng_katta(*sonlar):
#     return max(sonlar)
# print(eng_katta(6,63,9))

#5
# def user_info(**malumotlar):
#     for k,v in malumotlar.items():
#         print(f"{k}:{v}")
# user_info(ism="Diyorbek",yosh=14)

#6
# def kitob_info(**kwargs):
#     print(f"{kwargs.get('kitob')}({kwargs.get('nomi')}")
# kitob_info(kitob="badiy",nomi='cholpon')

#7

# def ortacha(*sonlar):
#     return sum(sonlar)/ len(sonlar)
# print(ortacha(103,40,42))

#8
# def car_info(**kwargs):
#     print(f"{kwargs.get('model')}({kwargs.get('yil')}")
# car_info(model='malibu',yil=2024)

#9
#
# def musbat(*sonlar):
#     m=[]
#     for son in sonlar:
#         if son<0:
#             m.append(son)
#     print(m)
# musbat(45,-25,5,-9,8,-15)

#10

# def show_data(*args,**kwargs):
#     print("Args:",args)
#     print("Kwargs:",kwargs)
# show_data(1,2,3,ism="Hasan",shahar="Denov")




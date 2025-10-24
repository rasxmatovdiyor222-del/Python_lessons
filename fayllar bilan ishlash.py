#1 fayl yaratish yozish
# f=open("test.txt","w", encoding="utf-8")
# f.write("salom Python\n")
# f.write("xfvbklsjdldjfbkjlsd")
# f.close()

#2faylga 3ta qator yozish
# f=open("test.txt","r",encoding="utf-8")
# mazmun=f.read()
# print(mazmun)
# f.close()

#3 faylni oqib ekranga chiqarish
# with open("test.txt","a",encoding="utf-8")as f:
#     f.write("\nYangi qator qoshildi.")

# #4 har biatorni alohida chiqarish
# with open("test.txt","r",encoding="utf-8") as f:
#     test_list=f.readlines()
# print(test_list)

#5 faylga royaxat yozish
# malumotlar=["Ali\n","hasan\n","aziza\n"]
# with open("test.txt","w",encoding="utf-8")as f:
#     f.writelines(malumotlar)

#6 fayldsan royxat oqish
# with open("test.txt","r",encoding="utf-8") as f:
#     test_list= f.readlines()
# print(test_list)

#7 yangi faylga foydalanuvchidan ksoraladigan matn olish
# matn=input("matn kiriting:")
# with open("test.txt","r",encoding="utf-8") as f:
#     print(f.readline().strip())

#8
# with open("test.txt","r",encoding="utf-8") as f:
#     print(f.readline().strip())

#9
# with open("test.txt","a",encoding="utf-8") as f:
#     f.write("yana bir qator.\n")

#10
# with open("test.txt","rb") as orginal:
#     with open("test.txt","wb") as copy:
#         copy.write(orginal.read())

# M A S H I Q L A R

#1
# with open("info.txt","w",encoding="utf-8") as f:
#     f.write("Salom")
#     f.write("Allik")
#     f.write("Diyor")

#2.
# with open("info.txt","r",encoding="utf-8") as f:
#     for line in f:
#         print(line.strip())

#3
# ism=input("ismingizni kiriting: ")
# with open("ismlar.txt","w",encoding="utf-8") as f:
#     f.write(ism)

#4

# with open("ismlar.txt","r") as f:
#    n= f.readline()
#    if len(n)>5:
#      print(n)

# 5
# with open("sonlar.txt","r", encoding="utf-8") as f:
#     n=f.read().rsplit()
#     y=0
#     for i in n:
#         y+=int(i)
#
#     print(y)



#6
# with open("ismlar.txt","r",eprint(r)
#     result=f.readlines()
#     r=[]
#     for i in result:
#         r.append(i.split())


#7
# matn=input("matn kiriting: ")
# with open("matn.txt","a",encoding="utf-8") as f:
#     f.write(matn)
#
# with open("matn.txt","r",encoding="utf-8") as f:
#     print(f.readline().strip())

#8
# with open("data.txt","r",encoding="utf-8") as f:
#     f.write("yana bir qator"


#9

# with open("test.txt","r",encoding="utf-8") as f:
#     for i, m, in enumerate(f,start=1):
#         if i%2==0:
#             print(f"{i}-qator {m}")

#10
# with open("1-hafta_1-kun_HTML_asoslari.pdf","rb") as orginal:
#     with open("1-hafta_1-kun_HTML_asoslari.pdf","wb") as copy:
#         copy.write(orginal.read())


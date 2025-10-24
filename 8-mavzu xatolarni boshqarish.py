# while True:
#     try:
#         son=int(input("son: "))
#         natija=10/son
#         print("Natija",natija)
#     except ZeroDivisionError:
#         print("nolga bulish mumkin emas")
#         break
#     except ValueError:
#         print("Son kiriting matn emas")
#         break
#     finally:
#         print("Dastur ishini to'xtatdi")


#2
# try:
#     f=open("yoq.txt","r",encoding='utf-8')
# except FileNotFoundError:
#     print("Fayl topilmadi!")

#4
# try:
#     f=open("test.txt","w",encoding='utf-8')
#     f.write("Salom!")
# except:
#     print("xatolik!!")
# finally:
#     f.close()
#     print("fayl yopildi")

 # A M AL I Y  K O D L A R ! ! !

 #1 NOLGA BOLISHNI OLDINI OLISH
# try:
#      print(5/0)
# except ZeroDivisionError:
#      print("Nolga bolish mumkin emas!")

#2  FAYLNI OQISH VA XATONI USHLASH
# try:
#     open("yoq_fayl.txt","r")
# except FileNotFoundError:
#     print("fayl mavjud emas!")

#3 INTGA OGIRISH XATOSI
# try:
#     son=int("abc")
# except ValueError:
#     print("Faqat raqam kiriting!")

#4 FINALLIY BILAN FAYL YOPISH
# try:
#     f=open("test.txt","w")
#     f.write("Matn")
# except:
#     print("Xatolik yuz berdi!!")
# finally:
#     f.close()

#5  BIR NECA EXPECT
# try:
#     print(10/int("abc"))
# except ZeroDivisionError:
#     print("Nolga bolinmaydi!")

#6 RAISE SHLATISH
# yosh=16
# if yosh<18:
#     raise Exception("Ruxsat yoq!")

#7 WHILE BILAN XATONI USHLASH
# while True:
#     try:
#         son=int(input("son: "))
#         break
#     except ValueError:
#         print("faqat son kiriting!!")

#9 FOYDALANUVCHI KIRITGAN FAYLNV OCHISH
# try:
#     Ist=[1,2,3]
#     print(Ist[5])
# except IndexError:
#     print("Indeks diapazondan tashqarida!")

#10 lugatda kalit xatosi
# try:
#     d={"ism":"Ali"}
#     print(d["yosh"])
# except KeyError:
#     print("bunday kalit yoq!")


# M A S H I Q L A R:
#1
# try:
#     son=int(input("sonni kiriting: "))
#     natija=10/son
#     print("Natija",natija)
# except ZeroDivisionError:
#     print("nolga bolish mumkin emas")

#2
# try:
#     nom=input("Fayl nomi: ")
#     open(nom,"r")
# except FileNotFoundError:
#     print("Fayl topilmadi!")

#3
# try:
#     son=int("abc")
# except ValueError:
#     print("ValueEror")

#4
# try:
#     son=int(input("son: "))
#     natija=10/son
#     print("Natija",natija)
# except Exception as e:
#     print("xatolik yuz berdi")
#
#
#
# finally:
#     print("Dastur ishini to'xtatdi")

#5
# try:
#     f=open("test.txt","w")
#     f.write("Matn")
# except:
#     print("Xatolik yuz berdi!")
# finally:
#     f.close()

#6
# yosh=19
# if yosh<18:
#     raise Exception("ruxsat yoq!!!")

#7
# L=[1,2,3,4,5,6,7,8]
# try:
#     n=int(input("Index kiriting: "))
#     print(L[n])
# except IndexError:
#     print("Noto'gri index kiritilgan")

#8
# lugatlar=()
# maktab=61
# yosh=14
# sinf=8

#9
# try:
#     d={"ism":"ali"}
#     print(d["yosh"])
# except KeyError:
#     print("bunday kalit yoq!")
# uquvchi={
#     "ism":"ali",
#     "yosh":23,
#     "institut":"tatu"
# }
# try:
#     print(uquvchi["ism"])
# except KeyError:
#     print("mavjud bolmagan kalit sozi yozilgan")

#9
# try:
#     print(10/int("abc"))
# except ValueError:
#     print(print("raqam kiritilishi kerak!"))
# except ZeroDivisionError:
#     print("Nolga bolinmaydi")

#10
# try:
#     f=open("test.txt","w")
#     f.write("matn")
# except:
#     print("Dastur tugadi")
# finally:
#     f.close()



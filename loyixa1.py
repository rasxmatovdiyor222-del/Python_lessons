print("oddiy kalkulyator")
print("amallar:+-*/ // % **")
print("Chiqish uchun 'exit' deb yozing")

while True:
#1.Amal tanlash
    amal=input(" Amalni kiriting: ")


#CHIQISH SHARTI
    if amal.lower()=="exit":
        print("dastur toxtadi")
        break


        #2. sonlarni kiritish
    try:
        son1=float(input("birinchi son"))
        son2=float(input("ikkinchi son:"))
    except ValueError:
        print("xatolik:faqat son kiriting!")
        continue

    #3. hisoblash shartlari
    if amal=="+":
        natija=son1 + son2

    elif amal =="-":
        natija=son1-son2

    elif amal =="*":
        natija=son1*son2

    elif amal=="/":
        if son2 !=0:
            natija=son1/son2

        else:
            print("xatolik:nolga bolish mumkin emas!")
            continue
    elif amal=="//":
        if son2 !=0:
            natija=son1//son2

        else:
            print("xatolik:nolga bolish mumkin emas!")
            continue
    print(f"Natija:{son1}{amal}{son2}={natija}")


 0






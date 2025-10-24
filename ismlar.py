#Boshlangich royxat
ismlar=["Diyor","Sarvar","elyor","jahongir"]

while True:
    print("\n=== ISMIMLAR ROYXATINI BOSHQARUV DASTURI===")
    print("""
        1  ism qoshish 
        2  belgilangan joyiga ism qoshish
        3  ismni qiymati boyicha ochirish
        4  Indeks boyicha ochirish
        5  Royxatni korsatish
        6  Saralash A-Z sort
        7  saralash Z-A sort reverse=True
        0  chiqish
        """)

    tanlov=input("Tanlang: ").strip()

    if tanlov== "1":
        ism=input("Qoshiladigan ism: ").strip()
        ismlar.append(ism)
        print(f" '{ism}' qoshildi.")

    elif tanlov == "2":
        print("joriy royxat:",ismlar)
        idx= int(input("Qaysi indeksga qoshamiz?"))
        ism=input("Qoshiladigan ism:").strip()
        ismlar.insert(idx,ism)
        print(f" '{ism}'{idx}-indeksga qoshildi.")

    elif tanlov=="3":
        print("joriy royxat:",ismlar)
        ism=input("O'chiriladigan ism(qiymat boyicha0):").strip()
        if ism in ismlar:
            ismlar.remove(ism)
            print(f" '{ism}' ochirildi.")
        else:
            print(f" '{ism}' topilmadi.")

    elif tanlov=="4":
        print("print joriy royxat:",ismlar)
        idx=int(input("ochiriladigan indeks"))
        if 0 <=idx <len(ismlar):
            del ismlar[idx]
            print(f" '{idx}-indexdagi ism ochirildi.")
        else:
            print("bunday index mavjud emas.")

    elif tanlov=="5":
        print("joriy royxat:",ismlar)

    elif tanlov=="6":
        ismlar.sort()
        print("A-Z boyicha saralanadi:",ismlar)

    elif tanlov == "7":
        ismlar.sort(reverse=True)
        print("Z-A boyicha saralanadi:",ismlar)

    elif tanlov=="0":
        print("Chiildi.Xayr!")
        break
    else:
        print("Noto'g'ri tanlov kiritildi. Qayta urinib koring.")










kantaklar = {}

while True:
    print("""
======= MENU ========
1. Kontakt qo'shish
2. Barcha kontaktlarni ko'rish
3. Kontakt qidirish
4. Kontaktni o'chirish
5. Kontaktni tahrirlash
6. Chiqish
=====================
""")

    menu = input("Menuni kiriting -> ").strip()

    # 1. Yangi kontakt qo'shish
    if menu == "1":
        ism = input("Ismni kiriting -> ").strip().capitalize()

        if ism == "":
            print("Ism bo'sh bo'lishi mumkin emas!")
        elif ism in kantaklar:
            print("Bu kontakt allaqachon mavjud!")
        else:
            raqam = input("Raqamni kiriting -> ").strip()
            if raqam == "":
                print("Raqam bo'sh bo'lishi mumkin emas!")
            else:
                kantaklar[ism] = raqam
                print(f"{ism} kontakti qo'shildi!")

    # 2. Barcha kontaktlarni ko'rish
    elif menu == "2":
        if len(kantaklar) == 0:
            print("Kontaktlar ro'yxati bo'sh!")
        else:
            print("\n--- Barcha kontaktlar ---")
            for ism, raqam in kantaklar.items():
                print(f"Ism: {ism}, Raqam: {raqam}")

    # 3. Kontakt qidirish
    elif menu == "3":
        ism = input("Qidirilayotgan ismni kiriting -> ").strip().capitalize()

        if ism in kantaklar:
            print(f"Ism: {ism}, Raqam: {kantaklar[ism]}")
        else:
            print("Bunday kontakt mavjud emas!")

    # 4. Kontaktni o'chirish
    elif menu == "4":
        ism = input("O'chiriladigan kontakt ismini kiriting -> ").strip().capitalize()

        if ism in kantaklar:
            del kantaklar[ism]
            print(f"{ism} kontakti o'chirildi!")
        else:
            print("Bunday kontakt mavjud emas!")

    # 5. Kontaktni tahrirlash (raqamini o'zgartirish)
    elif menu == "5":
        ism = input("Tahrirlanadigan kontakt ismini kiriting -> ").strip().capitalize()

        if ism in kantaklar:
            yangi_raqam = input("Yangi raqamni kiriting -> ").strip()
            if yangi_raqam == "":
                print("Raqam bo'sh bo'lishi mumkin emas!")
            else:
                kantaklar[ism] = yangi_raqam
                print(f"{ism} kontaktining raqami yangilandi!")
        else:
            print("Bunday kontakt mavjud emas!")

    # 6. Dasturdan chiqish
    elif menu == "6":
        print("Dastur yakunlandi. Xayr!")
        break

    # Noto'g'ri menyu tanlansa
    else:
        print("Noto'g'ri tanlov! Iltimos, 1 dan 6 gacha raqam kiriting.")

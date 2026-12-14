kantaklar={}

while True : 
   print("""
=======MENU========
1.Kontakt qo'shish
2.Barcha kontaktlarni ko'rish
3.Kontakt qidirish
4.Kontaktni o'chirish
5.Kontaktni tahrirlash
6.Chiqish 
""")

   menu = int(input("Menuni kiriting -> "))

   if menu == 1:
      ism = str(input("Isimni kiriting -> "))
      if ism in kantaklar:
         print("Bu kantaktakt mavjud!")

      elif ism == ' ':
         print("Ism bo'sh bo'lishi mumkin emas!")
      else:
         raqam = str(input("Raqamni kiiting-> "))
         kantaklar[ism.capitalize()]=raqam
         print(f"{ism} kantakt qo'shildi!")

   if menu == 2:
      if len(kantaklar)== 0:
         print("Kantakt bo'sh!")
      else:
         for ism, raqam in kantaklar.items():
            print(f"Ism: {ism}, Raqam: {raqam}")


   if menu == 3:
      ism = str(input("Ismni kiriting ->  "))
      if ism.capitalize() not in kantaklar:
         print("Kantakt mavjud emas!")

      else:
         print(f"Ism: {ism.capitalize()}, Raqam: {kantaklar[ism.capitalize()]}")
        

      
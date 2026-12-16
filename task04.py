

products = {
    1: {"name": "Laptop", "price": 800, "stock": 5},
    2: {"name": "Telefon", "price": 500, "stock": 10},
    3: {"name": "Quloqchin", "price": 50, "stock": 15},
    4: {"name": "Klaviatura", "price": 30, "stock": 20}
}

savatcha = {
    
}

while True:
    print("""
========= ONLINE SHOP =========
1. Barcha mahsulotlar
2. Mahsulot qidirish
3. Savatchaga qo'shish
4. Savatchani ko'rish
5. Savatchadan mahsulot o'chirish
6. Sotib olish
0. Chiqish
================================
""")

    menu = int(input("Menuni kiriting -> "))

    if menu == 1:
        for id, product in products.items():
            print(f"id:{id}")
            print(f"name: {product['name']}")
            print(f"price: {product['price']} $")
            print(f"stock: {product['stock']}")


    elif menu == 2:
        product_id = int(input("Mahsulotni ID sini kiriting -> "))
        if product_id in products:
            product = products[product_id]
            print(f"id:{product_id}")
            print(f"name: {product['name']}")
            print(f"price: {product['price']} $")
            print(f"stock: {product['stock']}")

        else:
            print("Bunday ID da mahsulot mavjud emas!")


    elif menu == 3:
        product_id = int(input("Mahsulotni ID sini kiriting -> "))
        if product_id in products:
            product = products[product_id]
            print(f"id:{product_id}")
            print(f"name: {product['name']}")
            print(f"price: {product['price']} $")
            print(f"stock: {product['stock']}")

            soni = int(input("Sonini kiriting -> "))
            bor_soni = savatcha.get(product_id, 0)

            if soni <= 0:
                print("Miqdor 0 dan katta bo'lishi kerak!")
            elif soni + bor_soni > product['stock']:
                print(f"Omborda yetarli mahsulot yo'q! Mavjud: {product['stock']} ta")
            else:
                savatcha[product_id] = bor_soni + soni
                print(f"{product['name']} ({soni} ta) savatchaga qo'shildi!")
                stock_qoldiq = product['stock'] - soni
                product['stock'] = stock_qoldiq

        else:
            print("Bunday ID da mahsulot mavjud emas!")


    elif menu == 4:
        if len(savatcha) == 0:
            print("Savatchada mahsulot mavjud emas!")
        else:
            for product_id, son in savatcha.items():
                product = products[product_id]

                summa = son * product['price']

                print(f"Name: {product['name']}")
                print(f"Price: {product['price']} $")
                print(f"Stock: {son}")
                print(f"Jami: {summa} $")
                print("----------------------")





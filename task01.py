ism = input("Ismingizni kiriting -> ")

baho1 = int(input("1-bahoni kiriting -> "))
baho2 = int(input("2-bahoni kiriting -> "))
baho3 = int(input("3-bahoni kiriting -> "))

ortacha_qiymat = (baho1 + baho2 + baho3) / 3

print(f"\nO'quvchi: {ism}")
print(f"O'rtacha baho: {ortacha_qiymat:.2f}")

if 86 <= ortacha_qiymat <= 100:
    print("A'lo")

elif 71 <= ortacha_qiymat < 86:
    print("Yaxshi")

elif 56 <= ortacha_qiymat < 71:
    print("Qoniqarli")

else:
    print("Qoniqarsiz")
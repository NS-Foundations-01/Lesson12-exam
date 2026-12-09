sonlar = []
musbat = []
manfiy = []
juft = []
toq = []

for i in range(10):
    sonlar.append(int(input(f" {i + 1} - sonni kiriting -> ")))

print("Kiritilgan sonlar")
print(sonlar)
for son in sonlar:
    if son > 0:
        musbat.append(son)

print("Musbat sonlar")
print(musbat)

for son in sonlar:
    if son < 0:
        manfiy.append(son)

print("Manfiy sonlar")
print(manfiy)

for son in sonlar:
    if son%2 == 1:
        toq.append(son)
    else:
        juft.append(son)


print("Juft sonlar")
print(juft)
print("Toq sonlar")
print(toq)

print("Yig'indisi")
print(sum(sonlar))

ortacha_qiymat = sum(sonlar)/10
print("O'rtacha qiymat")
print(ortacha_qiymat)

print("Enga katta qiymat")
print(max(sonlar))

print("Eng kichik qiymat")
print(min(sonlar))
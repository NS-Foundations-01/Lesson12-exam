sonlar = []
musbat = []
manfiy = []
toq = []
juft = []

 
for i in range(1,11) :
   sonlar.append(int(input(f"{i}-sonni kiriting")))


for son in sonlar: 
    if son < 0 :
        musbat.append(son)
    elif son < 0 :
        manfiy.append(son)
    else:
      print("0 sonni kiriting")
print(f"musbat sonlar {musbat}")
print(f"manfiy sonlar {manfiy}")

for son in sonlar :
    if son % 2 == 0 :
        juft.append(son)
    else:
       toq.append(son)
print(f"juft sonlar {juft}")
print(f"toq sonlar { toq}")

print(sum(sonlar))
print(min(sonlar))
print(max(sonlar)) 



         
   
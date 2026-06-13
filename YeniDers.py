sayı = int(input("bir sayı giriniz "))
x = True
for a in range(2, sayı):
    if sayı %a == 0:
        x=False
        break
if x == True:
    print(f"{sayı} sayısı asaldır.")
else: 
    print(f"{sayı} sayısı asal değildir.")
print("deneme 1 2 ")
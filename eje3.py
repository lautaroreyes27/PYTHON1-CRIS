import os
os.system("cls")

nom1 = float(input("pon un número: "))
nom2 = float(input("pon otro número: "))

print("que operación queres \n 1:suma \n 2:resta \n 3:multiplicación \n 4:divición \n")
op = int(input("operacoión: "))

res = float()

if op == 1:
    res = nom1 + nom2
    print(res)
elif op == 2:
    res = nom1 - nom2
    print(res)
elif op == 3:
    res = nom1 * nom2
    print(res)
elif op == 4:
    res = nom1 / nom2
    print(res)
else:
    print("erorr")
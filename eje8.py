import os
os.system("cls")

num = int(input("pon un número: "))

if num > 0:
    print("es positivo bro ")
elif num == 0:
    print("es 0 ")
else:
    print("es negativo bro ")

if num % 2 == 0:
    print("es par ")
else:
    print("es impar ")
cant = int(input("cantidad: "))
positivos = 0
negativos = 0
ceros = 0

print("numeros:")
for i in range(cant):
    num = float(input())
    if num > 0:
        positivos += 1
    elif num < 0:
        negativos += 1
    else:
        ceros += 1

print(f"positivos: {positivos}")
print(f"negativos: {negativos}")
print(f"ceros: {ceros}")
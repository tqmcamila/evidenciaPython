cant = int(input("cantidad de numeros: "))
numeros = []

print("numeros:")
for i in range(cant):
    num = int(input())
    numeros.append(num)

pares = 0
impares = 0

for n in numeros:
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"pares: {pares}")
print(f"impares: {impares}")
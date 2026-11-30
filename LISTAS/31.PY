cant = int(input("cantidad de numeros: "))
numeros = []

print("numeros:")
for i in range(cant):
    num = int(input())
    numeros.append(num)

mayor = numeros[0]
menor = numeros[0]

for n in numeros:
    if n > mayor:
        mayor = n
    if n < menor:
        menor = n

print(f"mayor: {mayor}")
print(f"menor: {menor}")
cant = int(input("cantidad de elementos: "))
lista1 = []
lista2 = []

print("lista 1:")
for i in range(cant):
    lista1.append(int(input()))

print("lista 2:")
for i in range(cant):
    lista2.append(int(input()))

combinada = []
for n in lista1:
    combinada.append(n)
for n in lista2:
    combinada.append(n)

print("lista combinada:")
for n in combinada:
    print(n)
cant = int(input("cantidad de numeros: "))
lista = []

print("lista:")
for i in range(cant):
    num = int(input())
    lista.append(num)

for i in range(len(lista)):
    for j in range(i + 1, len(lista)):
        if lista[j] < lista[i]:
            temp = lista[i]
            lista[i] = lista[j]
            lista[j] = temp

print("lista ordenada:")
for n in lista:
    print(n)
cant = int(input("cantidad de numeros: "))
lista = []

print("lista:")
for i in range(cant):
    num = int(input())
    lista.append(num)

sin_repetidos = []
for n in lista:
    if n not in sin_repetidos:
        sin_repetidos.append(n)

print("lista sin elementos repetidos:")
for n in sin_repetidos:
    print(n)
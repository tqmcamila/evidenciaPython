cant = int(input("cantidad de numeros: "))
lista = []

print("lista:")
for i in range(cant):
    lista.append(int(input()))

mayor = lista[0]
for n in lista:
    if n > mayor:
        mayor = n

segundo_mayor = None
for n in lista:
    if n != mayor:
        if segundo_mayor is None or n > segundo_mayor:
            segundo_mayor = n

print(f"el segundo número mayor es: {segundo_mayor}")
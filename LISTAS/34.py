cant = int(input("cantidad de numeros: "))
lista = []

print("lista:")
for i in range(cant):
    num = int(input())
    lista.append(num)

buscar = int(input("numero a buscar: "))
encontrado = False

for i in range(len(lista)):
    if lista[i] == buscar:
        print(f"el numero {buscar} se encuentra en la posicion {i}")
        encontrado = True
        break

if not encontrado:
    print(f"el numero {buscar} no se encuentra en la lista")
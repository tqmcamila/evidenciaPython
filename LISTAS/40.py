cant = int(input("cantidad de productos: "))
compras = []

print("productos:")
for i in range(cant):
    producto = input()
    compras.append(producto)

print("lista de compras:")
for i in range(len(compras)):
    print(f"{i + 1}. {compras[i]}")
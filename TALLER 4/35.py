cant = int(input("cantidad de palabras: "))
palabras = []

print("palabras:")
for i in range(cant):
    palabra = input()
    palabras.append(palabra)

print("lista invertida:")
print()
for i in range(len(palabras) - 1, -1, -1):
    print(palabras[i])
a = int(input("ingrese primer numero: "))
b = int(input("ingrese segundo numero: "))

aux = a
a = b
b = aux

print ("despues del intercambio:")
print (f"numero A: {a}")
print (f"numero B: {b}")
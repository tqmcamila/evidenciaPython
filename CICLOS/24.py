n = int(input("ingrese numero entero positivo: "))
acumulado = 1

for i in range(1,n + 1):
    acumulado *= i

print(f"el factorial de {n} es: {acumulado}")
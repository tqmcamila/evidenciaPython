n = int(input("ingrese número entero positivo: "))
acumulado = 0

for i in range(1, n + 1):
    acumulado += i
print(f"la suma de los primeros {n} numeros es: {acumulado}")
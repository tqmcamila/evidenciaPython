n = int(input("ingrese numero entero positivo: "))
acumulado = 0

for i in range(2, n + 1, 2):
    acumulado += i
    print(i, end=" ")

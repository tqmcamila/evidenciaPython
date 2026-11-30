n = int(input("ingrese numero entero: "))
acumulado = 0

for i in range(1, 11):
    acumulado += i
    multiplicacion = n * i
    print(f"{n} x {i} = {multiplicacion}")
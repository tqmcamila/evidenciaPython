cant = int(input("cuantas notas desea registrar: "))
acumulador = 0

for i in range(cant):
    notas = float(input("ingrese las notas: "))
    acumulador += notas
promedio = acumulador / cant

print(f"el promedio de las notas es: {promedio: .2f}")



nombre = (input("cuál es su nombre?: "))
print (f"empleado: {nombre}")

horas_trabajadas = int(input("ingrese cantidad de horas trabajadas"))
print (f"horas trabajadas: {horas_trabajadas}")

valor = int(input("cuánto le pagan la hora?: "))
print (f"valor por hora: {valor}")

calculo = horas_trabajadas * valor

print (f"salario total: {calculo}")
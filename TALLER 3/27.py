n = int(input("numero: "))
suma_imp = 0

for i in range(1, n + 1):
    if i % 2 != 0:
        suma_imp += i

print(f"la suma de los numeros impares es: {suma_imp}")
texto = input("palabra: ")
vocales = 0

for letra in texto.lower():
    if letra in "aeiouáéíóú":
        vocales += 1

print(f"la palabra contiene {vocales} vocales")
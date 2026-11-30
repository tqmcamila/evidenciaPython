uno = int(input("ingrese primer número: "))
dos = int(input("ingrese segundo número: "))
tres = int(input("ingrese tercer número: "))

if uno > dos and uno > tres:
    print(f"el número mayor es: {uno}")

elif uno < dos and tres < dos:
    print(f"el número mayor es: {dos}")

else :
   print(f"el numero mayor es: {tres}") 
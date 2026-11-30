edad = int(input("qué edad tienes?: "))

if edad>= 0 and edad<= 12:
    print("clasificación: niño")

elif edad>= 13 and edad<=17:
    print("clasificacion: adolescente")

elif edad>=18 and edad<= 59:
    print("clasificacion: adulto")

else:
    print("clasificacion: adulto mayor")
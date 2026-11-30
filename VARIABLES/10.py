pesos = int(input("pesos colombianos: "))

dolares = pesos / 4000
euros = pesos / 4600

print(f"pesos colombianos: ${pesos}")
print(f"dolares: ${dolares:.2f} USD")
print(f"euros: €{euros:.2f} EUR")
compra = int(input("ingrese valor de su compra: "))

if compra> 500000:
    descuento = compra * 10 // 100
    total = compra - descuento
    print(f"descuento: ${descuento}")
    print(f"total a pagar: ${total}")

else:
    print(f"total a pagar: ${compra}")


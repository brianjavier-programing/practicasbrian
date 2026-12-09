t=input("¿Cuantos boletos necesitan? ")
try:
    c=int(t)
    print(f"Boletos solicitados: {c}")
except ValueError:
    print("Escribe un numero entero")
print("Fin del registro")
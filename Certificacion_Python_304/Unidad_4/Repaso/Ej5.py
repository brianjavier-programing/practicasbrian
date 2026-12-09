t=input("Numero entero: ")
try:
    n=int(t)
except ValueError:
    print("El dato no es entero")
else:
    print(f"El dobler es {n*2}")
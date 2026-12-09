import sys
if len(sys.argv) != 3:
    sys.exit("Uso: python Ejercicio10.py NOMBRE REPETICIONES")
n= sys.argv[1]
r=int(sys.argv[2])
print(f"Hola, {n}. Repeticiones: {r}") 
import sys
import math

if len(sys.argv) != 2:
    sys.exit("Uso: python raiz.py NUMERO")
n=float(sys.argv[1])
r=math.sqrt(n)
print(f"La raiz cuadrada de {n} es :{r}")
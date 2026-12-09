# brian javier gomez
def cp(a,b,c):
    p=(a+b+c)/3

    if p > 10:
        raise ValueError("Tu promedio no puede ser mayor a 10")
    
    return p

a=float(input("Ingresar un numero:"))
b=float(input("Ingresar un numero:"))
c=float(input("Ingresar un numero:"))

print(cp(a,b,c))

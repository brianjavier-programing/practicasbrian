n=input("Cantidad de minutos: ")
def f(n):
    if n / 60:
        raise ValueError("El numero debe de ser entero")
    print
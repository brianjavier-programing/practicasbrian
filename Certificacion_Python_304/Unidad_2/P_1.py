def sc(*c):
    return sum(c)
n1=float(input("Ingresa la calificacion 1:"))
n2=float(input("Ingresa la calificacion 2:"))
n3=float(input("Ingresa la calificacion 3:"))
n4=float(input("Ingresa la calificacion 4:"))
print(n1,n2,n3,n4)
print(sc(n1,n2,n3,n4)/4)
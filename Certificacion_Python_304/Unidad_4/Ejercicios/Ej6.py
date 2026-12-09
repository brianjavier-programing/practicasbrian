a= open("Registro.txt","w",encoding="UTF-8")
try:
    a.write("Inicio de la sesion \n")
finally:
    a.close()
    print(a.closed)
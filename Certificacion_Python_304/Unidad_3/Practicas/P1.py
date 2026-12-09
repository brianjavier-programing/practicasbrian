def g():
   a=input("Cual es tu nombre: ")
   b=input("Cual es tu grupo: ")
   c=input("Cual es tu promedio: ")
   try:
      with open("Datos.txt","x",encoding="UTF-8") as archivo:
           archivo.write(f"Nombre: {a} \n")
           archivo.write(f"Grupo: {b} \n")
           archivo.write(f"Promedio {c} \n")
           print("Archivo creado")
   except FileExistsError:
    print("Ya existe el archivo")
def l():
    with open("Datos.txt", "r", encoding="UTF-8") as archivo:
            archivo.seek(0)
            for linea in archivo:
                print(linea.rstrip("\n"))
print("1.Crear un archivo")
print("2.Leer archivo")
p=int(input("Intruduce tu opcion (1/2):"))
if p==1:
    g()
elif p !=1 or 2:
    print("ERORR, Ingresa opcion valida")
else:
    l()
#Ejemplo con X crear un archivo nuevo, si el archivo
# Ya existe se generas un error
try:
    with open("Asistencias.txt","x",encoding="UTF-8") as archivo:
        archivo.write("Hola queridos alumnos del 304\n")
        archivo.write("Es un placer programar con ustedes")
        print("Archivo creado")
except FileExistsError:
    print("Ya existe el archivo")
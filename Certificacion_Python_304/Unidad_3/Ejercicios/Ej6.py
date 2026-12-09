with open("Asistencias.txt", "r", encoding="UTF-8") as archivo:
    #Lee todo lo que qeuda y lo devuelve en una sola cadena
    r=archivo.read()
    print("Texto restante:", repr(r))
    #El cursor ya esta el final del archivo 
    print("Lectura final:", repr(archivo.readline()))
    #Regresar el cursor al inicio para leer otras vez.
    archivo.seek(0)
    #Recorre las lineas una por una
    for linea in archivo:
        print(linea.rstrip("\n"))
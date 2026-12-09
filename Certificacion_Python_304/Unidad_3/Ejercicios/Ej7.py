"""Demuestra como crear, verificar y eliminar un archivo de prueba"""
import os 
from tempfile import TemporaryDirectory
#Crear una carpeta temporal que se limpia al salior del bloque with
with TemporaryDirectory() as c:
    #Construye la ruta de borrador.txt dento de la carpeta temporal 
    r=os.path.join(c,"Borrador.txt")
    #El modo x crea crea un arcvivo y evita sobre escribirlo
    with open(r, "x" ,encoding="UTF-8") as archivo:
        archivo.write("Prueba de eliminacion")
    #exists()comprueba si la ruta existe e isfile() comprueba si el archivo existe
    print("Existe", os.path.exists(r))
    print("Es archivo", os.path.isfile(r))
    #El bloque with open() ya cerro el archivo ahora ya se puede eliminar
    os.remove(r)
    print("Aun existe", os.path.exists(r))

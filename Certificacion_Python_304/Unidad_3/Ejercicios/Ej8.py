"""Intentar eliminar un archivo y avisa si el archivo"""
import os
try:
    #Busca el archivoen la carfpeta de trabajo y intenta eliminarlo
    os.remove("Borrador.txt")
except FileNotFoundError:
    print("El archivo ya no existe")

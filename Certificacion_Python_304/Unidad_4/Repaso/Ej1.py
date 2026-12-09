"""EVITANDO UNA EXCEPCION ---Brian Javier Gomez---"""


def convertir(texto):
  try:
    return int(texto)
  except ValueError:
    return None


print(convertir("ocho"))
print(convertir("8"))

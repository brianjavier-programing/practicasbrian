def convertir_cm_a_metros(texto):
  try:
    cm = float(texto)
  except ValueError:
    print("Dato no válido")
  else:
    metros = cm / 100
    print(f"{metros}")
  finally:
    print("Fin del intento")


convertir_cm_a_metros("250")
convertir_cm_a_metros("dos")

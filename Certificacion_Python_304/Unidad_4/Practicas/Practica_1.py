def r(n):
   h= n//60
   m= n%60
   return h,m 

try:
   n=int(input("¿Cuantos minutos?: "))
   
except ValueError:
   print("Introduce enteros")
else:
   h,m = r(n)
   print(f"El resultado es {h} horas y {m} minutos")
finally:
   print("El programa se ha terminado")
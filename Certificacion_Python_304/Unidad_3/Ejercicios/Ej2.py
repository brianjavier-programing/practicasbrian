#Guardar el texto "Teclado" en la variable producto
p="Teclado"
#Declaramos la variable preciop y asignamps 83.30
pr=83.30
#Declaramos la variable total
t=pr*3
#Declaramos la variable descuento 
d=0.15
do=(t*d)
#Mostramosa el resultado de la pantalla
print(f"{p}:${t:.2f}")
#Mostramos el resultado en pantalla con f-string y .format
print("{}:${:.2f}".format(p,t))
print("Descuento",format(d,".0%"))
print("{}:${:.2f}".format(p,do))
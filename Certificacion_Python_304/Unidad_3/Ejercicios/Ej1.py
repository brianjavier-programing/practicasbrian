#Solicitamkos el dato
cl=input('Nombre:')
#Solicitamos el dasto cantidad
c=int(input('Cantidad:'))
#Solicitamos el dato precio 
p=float(input('Precio:')) 
#Calcular el total 
st=p*c
#Mostramos el total 
print("Total",st)
#Mostramos el subtotal
print(f"{cl}|subtotal|{st:.2f}")
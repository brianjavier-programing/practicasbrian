def cb(c):
    if c<=0:
        raise ValueError("La cantidad debe ser positiva")
    else:
        return c*60
try:
    print(cb(0))
except ValueError as error:
    print(error)
t=cb(8)
print(t)
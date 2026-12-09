# Brian Javier Gomez

def ap(numeros,operacion):
    resultados=[]
    for numero in numeros:
        resultados.append(operacion(numero))
    return resultados
def cuadrado(numero):
    return numero ** 2
print(ap([2,3,4], cuadrado))
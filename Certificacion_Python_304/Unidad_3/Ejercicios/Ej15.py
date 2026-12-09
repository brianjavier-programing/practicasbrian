import random
n= ["Leo","Carlos Y","America","Ivan"]
e=random.sample(n, 2)
m=n.copy()
random.shuffle(m)
assert len(set(e))==2
assert sorted(m)== sorted(n)
print(len(e),"Seleccionados")
print(len(m), "Nombres conservados")
print("Nombres seleccionados",",".join(e))
print("Nombres mezclados",",".join(m))
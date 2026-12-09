def rc(c):
    m=min(c)
    M=min(c)
    p = sum(c)/len(c)
    return m,M,p
minima,Maxima,media=rc([80,90,100])
print(minima,Maxima,media)
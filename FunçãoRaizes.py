def delta(a, b, c):
    return (b**2)-(4*a*c)
def bhaskara(a,b,c):
    d = delta(a,b,c)
    x1 = (-b+(d**0.5))/(2*a)
    x2 = (-b-(d**0.5))/(2*a)
    return x1,x2
saida = open('raizes.txt','w')
with open('coeficientes.txt', 'r')as entrada:
    for linha in entrada:
        coefs = list(map(float, linha.strip().split()))
        x1,x2 = bhaskara(coefs[0], coefs[1], coefs[2])
        saida.write(f'{x1}/{x2}\n')
saida.close()
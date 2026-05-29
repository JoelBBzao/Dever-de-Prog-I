lista = []
def ordem(num1, num2, num3):
    lista = []
    lista.append(num1)
    if num2 < num1:
        lista.insert(0, num2)
        if num3 < num2: lista.insert(0, num3)
        else:
            if num3 < num1: lista.insert(1, num3)
            else: lista.append(num3)
    else:
        lista.append(num2)
        if num2 > num3: lista.insert(1, num3)
        else: lista.append(num3)
    return lista
num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))
num3 = int(input("Digite o terceiro numero: "))
lindo = ordem(num1, num2, num3)
print(lindo)


lista1 = []
lista2 = []
def intercalador(lista1, lista2):
    lista3 = []
    for i in range(len(lista1)):
        lista3.append(lista1[i])
        lista3.append(lista2[i])
    return lista3
for i in range(5):
    num = int(input(f"Digite o {i+1}° número da lista 1: "))
    lista1.append(num)
for i in range(5):
    num = int(input(f'Digite o {i+1}° número da lista 2: '))
    lista2.append(num)
intercalado = intercalador(lista1, lista2)
print(intercalado)
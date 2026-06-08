dic = {'cotacao':{}, 'real':[], 'dolar':[]}
soma = 0
dolar = 1
data = 0
with open('compras.txt', 'r')as arq:
    for linha in arq:
        linha = linha.split()
        data = str(linha[0])
        dic['real'].append(linha[1])
        dic['dolar'].append(linha[2])
        if data not in dic:
            valor = float(input(f'Valor da cotação no dia {data}: '))
            dic['cotacao']['data']= valor
        else:
            valor = dic['cotacao']['data']

for i in dic['real']:
    soma+=float(i)
for d in dic['dolar']:
    convertido = valor * float(d)
    soma = soma + convertido
for x, y in dic['cotacao']:
    print(f'{x} -> {y}')
print(dic['cotacao']['data'])
print(f'O valor total comprado é de R${soma:.2f}')
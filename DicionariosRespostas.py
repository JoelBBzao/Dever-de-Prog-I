dic = {'sexo':[], 'idade':[], 'fuma':[]}
mul_fumante_AC40=0
hom_Nfumante_AB40=0
homem=0
mulher=0
fumantes = 0
i = 0
with open('respostas.txt', 'r')as arq:
    for linha in arq:
        linha = linha.split()
        dic['sexo'].append(linha[0])
        dic['idade'].append(linha[1])
        dic['fuma'].append(linha[2])
for k in dic['fuma']:
    if k == 'N':
        if dic['sexo'][i] == 'M' and int(dic['idade'][i])<40:
            hom_Nfumante_AB40 += 1
    else:
        if dic['sexo'][i] == 'F' and int(dic['idade'][i])>40:
            mul_fumante_AC40 += 1
    i +=1
for f in dic['fuma']:
    if f == 'S':
        fumantes += 1
for s in dic['sexo']:
    if s =='M':
        homem+=1
    else: mulher+=1
print(hom_Nfumante_AB40)
print(mul_fumante_AC40)
print(f'A porcentagem de fumantes no total de entrevistados é {fumantes/(homem+mulher):.2%}')
print(f'A porcentagem de homens não fumantes abaixo dos 40 no total de homens é {hom_Nfumante_AB40/homem:.2%}')
print(f'A porcentagem de mulheres fumantes acima dos 40 no total de mulheres é {mul_fumante_AC40/mulher:.2%}')

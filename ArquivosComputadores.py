dic = {'A':[], 'B':[],'C':[], 'D':[]}
qtdTrocas = 0
tempo = 0
qtdTempo = 0
with open('log_ftp.csv', 'r')as arq:
    for linha in arq:
        linha = linha.strip().split(',')
        dic['A'].append(linha[0])
        dic['B'].append(linha[1])
        dic['C'].append(linha[2])
        dic['D'].append(linha[3])
num = list(map(int, input('Insira o par de computador a ser analisado: ').split()))
x, y = num[0], num[1]

for i in range(len(dic['A'])):
    if (int(dic['A'][i]) == x and int(dic['B'][i]) == y) or (int(dic['A'][i])==y and int(dic['B'][i]) == x):
        qtdTrocas += 1
        tempo += float(dic['D'][i])
        qtdTempo+=1
print(f'Quantidade de trocas realizadas entre os computadores: {qtdTrocas}')
print(f'Velocidade média de transmissão: {tempo/qtdTempo:.2f}s')
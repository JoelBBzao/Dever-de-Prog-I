data = list(map(int, input('Insira a primeira data: ').split('/')))
dia = data[0]
mes = data[1]
ano = data[2]
data2 = list(map(int, input('Insira a segunda data: ').split('/')))
dia2 = data2[0]
mes2 = data2[1]
ano2 = data2[2]
dic1 = {'dia':dia, 'mes':mes, 'ano':ano}
dic2 = {'dia':dia2, 'mes':mes2, 'ano':ano2}
def comparar(dic1, dic2):
    if dic1 == dic2:
        return 0
    elif dic1['ano'] < dic2['ano'] or dic1['mes']<dic2['mes'] or dic1['dia']<dic2['dia']:
        return -1
    else: return 1
print(comparar(dic1, dic2))

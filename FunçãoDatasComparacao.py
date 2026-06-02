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
    ano1 = dic1['ano']*12
    mes1 = dic1['mes'] + ano1
    dia1 = dic1['dia'] + mes1*30
    ano2 = dic2['ano']*12
    mes2 = dic2['mes'] + ano2
    dia2 = dic2['dia'] + mes2*30
    if dia1 > dia2:
        return dia1-dia2
    else: return dia2-dia1
print(comparar(dic1, dic2))

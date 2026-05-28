def contIdade(tudo):
    idade = tudo.split()
    ano = int(idade[0])
    meses = int(idade[1])
    dias = int(idade[2])
    bissexto = ano//4
    meses = meses + (ano*12)
    dias = dias + (meses*30) + bissexto
    return dias
tudo = input('Digite sua idade completa: ')
print(f'Sua idade em dias é igual a: {contIdade(tudo)}')



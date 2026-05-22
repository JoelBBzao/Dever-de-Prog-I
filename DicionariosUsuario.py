nome = input('Insira seu nome: ')
idade = input('Insira sua idade: ')
sexo = input('Insira seu sexo: ')
dic = {'nome':nome, 'idade':idade, 'sexo':sexo,'telefones': [], 'redes':{}}
op = 0
while op != 6:
    print('\n1 - Mostrar todos os dados\n2 - Acrescentar um número de telefone')
    print('3 - Remover um número de telefone\n4 - Acrescentar uma rede social')
    print('5 - Remover uma rede social\n6 - Sair')
    op = int(input(''))
    match(op):
        case 1:
            print(f'Nome: {dic['nome']}')
            print(f'Idade: {dic['idade']}')
            print(f'Sexo: {dic['sexo']}')
            for t in dic['telefones']:
                print(t)
            for r,p in dic['redes'].items():
                print(f'{r} -> {p}')
        case 2:
            tel = input('Digite o número a ser adcionado: ')
            dic['telefones'].append(tel)
        case 3:
            tel = input('Insira o telefone a ser removido: ')
            dic['telefones'].remove(tel)
        case 4:
            rede = input('Digite a rede social: ')
            perfil = input('Digite o seu perfil: ')
            dic['redes'][rede] = perfil
        case 5:
            rede = input('Digite a rede social a ser removida: ')
            dic['redes'].pop(rede)

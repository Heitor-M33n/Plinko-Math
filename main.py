from src.models import PlinkoPascal_ProbabilityModule
from math import floor

print('+----------------------------------------- Plinko-Math ----------------------------------------+')
print('|          Defina os parâmetros usando os comandos 2 a 4, e visualize com o comando 1          |')
print('|  Essa ferramenta tem como função calcular a estatística e rentabilidade por trás do plinko   |')
print('|                 Basta inserir a quantidade de casas e suas respectivas taxas                 |')
print('+----------------------------------------------------------------------------------------------+')
module = None
i = ''

while i != '0':
    print('\nOpções: ')
    print('1. Visualizar dados')
    print('2. Definir quantidade de campos')
    print('3. Definir taxa de uma casa')
    print('4. Definir taxas')
    print('0. Sair\n')

    i = input('').strip()

    print()
    if i == '1': #poderia só ter usado rich, mas preferi apanhar com a manipulação de strings sem razão
        if not module:
            print('Defina a quantidade de campos antes')
            continue

        print(f'Informações do jogo {module.n}:')
        print(f'Rate average: {module.average_rentability}')
        print(f'Casos possíveis: {module.cases_total}')
        print(f'Probabilidade (+ casos) e rate:\n')

        probabilities = ' '
        lines = ' '
        rates = ' '
        for i in range(module.n + 1):
            s = f'{round(module.probabilities[i] * 100, 2)}% - {module.cases_list[i]}'
            probabilities += s + '   '
            lines += ('-' * len(s)) + '   '
            rates += (' ' * floor((len(s) - len(str(module.rates[i]))) / 2) + str(module.rates[i]) + ' ' * floor((len(s) - len(str(module.rates[i]))) / 2) + '   ') #if it works, it works
            if (len(s) - len(str(module.rates[i]))) % 2 != 0:
                rates += ' '

        print(probabilities + '\n' + lines + '\n' + rates)

    elif i == '2':
        try:
            n = int(input('Insira o nṹmero de campos do Plinko: ').strip()) - 1
            if module:
                module.n = n
            else:
                module = PlinkoPascal_ProbabilityModule(n)
        except ValueError:
            print('Insira um número.')
    elif i == '3':
        if not module:
            print('Defina a quantidade de campos antes')
            continue
        
        try:
            module.add_rate_by_slot(int(input(f'Insira o número do campo, de 1 a {module.n + 1}: ').strip()), float(input('Insira a taxa, >= 0: ').strip().replace(',', ',')))
        except ValueError:
            print('Insira um número.')
    elif i == '4':
        if not module:
            print('Defina a quantidade de campos antes')
            continue

        try:
            l = []
            for i in range(module.n + 1):
                l.append(float(input(f'Insira a taxa do campo {i + 1}: ').strip().replace(',', '.')))

            module.rates = l
        except ValueError:
            print('Insira um número')
    else:
        pass

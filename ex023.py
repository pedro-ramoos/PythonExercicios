num = int(input('Digite um número: '))
print('=' * 30)
print(f'Analisando o número {num}...')
print('=' * 30)


unid = num // 1 % 10
print(f'Unidade: {unid}')

dez= num // 10 % 10
print(f'Dezena: {dez}')

cent = num // 100 % 10
print(f'Centena: {cent}')

mil = num // 1000 % 10
print(f'Milhar: {mil}')
#calculando valor da viagem baseando nos km
dis = int(input('Qual a distância da sua viagem? '))
print(f'Você está prestes a realizar sua viagem de {dis}km')
if dis <= 200:
    valor = dis * 0.50

else:
    valor = dis * 0.45
print(f'E o valor da sua passagem será de R${valor:.2f}')

print('-' * 40 )
print('TENHA UMA ÓTIMA VIAGEM!')
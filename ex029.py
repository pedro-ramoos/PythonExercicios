#calculando se o carro levará multa pela sua veloc e o valor da multa
veloc = int(input('Digite a velocidade do carro: '))
print(' ')
if veloc > 80:
    print('MULTADO! Você excedeu a velocidade permitida da via que é de 80km/h. ')
    multa = (veloc - 80) * 7
    print(f'O valor da multa é de R${multa:.2f} e será punido com 5 pontos na carteira.')
else:
    print('Você não será multado, pois estava abaixo da velocidade permitida na via. ')

print('Boa viagem, dirija com segurança!')
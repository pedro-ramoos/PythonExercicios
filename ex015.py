dias = int(input('Quantos dias você alugou o carro? '))
km = float(input('Quantos km você andou com o carro? '))
diaria = 60
valorkm = 0.15
valor = (dias * diaria) + (valorkm * km)
print('O valor a pagar é de: R${:.2f}'.format(valor))

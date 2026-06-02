preço = float(input('Qual valor do produto?: '))
porcento = preço / 10
desconto = porcento / 2
valorcd = desconto - preço
print('O produto ficará no valor de R${} (com desconto de 5%) \n Valor original: R${} \n Valor do desconto: R${}'.format(valorcd, preço, desconto))
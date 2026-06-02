altura = float(input('Qual a altura da parede? '))
largura = float(input('Qual a largura da parede? '))
area = altura * largura
tinta = area / 2
print('Sua parede tem: \n {} metros de altura \n {} metros de largura \n {}m² de área. \n   Logo, a quantidade necessaria de tinta será: {} litros'.format(altura, largura, area, tinta))
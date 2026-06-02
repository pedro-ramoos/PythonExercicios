f = str(input('Digite uma frase: ').lower().strip())
print('A letra A aparece {} vezes na frase'.format(f.count('a')))
print('A primeira letra A aparece na posição {}'.format(f.find('a')+1))
print('A primeira letra A aparece na posição {}'.format(f.rfind('a')+1))
nome = str(input('Digite o seu nome completo: ')).strip()
print('Seu nome em maiusculo é {}'.format(nome.upper()))
print('Seu nome em minusculo é {}' .format(nome.lower()))
print('A quantidade de letras na frase é {}' .format(len(nome) - nome.count(' ')))

primeira_palavra = nome.split()[0]
quantidade = len(primeira_palavra)
print(f'A quantidade de letras da primeira palavra é {quantidade}')
from math import sqrt
ops = int(input('Qual o valor do cateto oposto (a)?: '))
adj = int(input('Qual valor do cateto adjacente (b)?: '))
hip = sqrt (ops ** 2 + adj ** 2)
print(f'O valor da hipotenusa é: {hip}')
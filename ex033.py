#verificando qual número é maior e menor
a = int(input('Digite o valor A: '))
b = int(input('Digite o valor B: '))
c = int(input('Digite o valor C: '))

#verificando qual num é menor
menor = a
if b < a and b < c:
    menor = b
if c < a and c < b:
    menor = c
print(f'O MENOR número é o {menor}')

#verificando qual num é maior
maior = a
if b > a and b > c:
    maior = b
if c > a and c > b:
    maior = c
print(f'O MAIOR número é o {maior}')
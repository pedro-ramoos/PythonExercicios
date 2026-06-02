print('+='*20)
print('ANALISADOR DE TRIÂNGULOS')
print('+='*20)
a = float(input('Digite o segmento A:  '))
b = float(input('Digite o segmento B:  '))
c = float(input('Digite o segmento C:  '))
if a + b > c and b + c > a and a + c > b:
    print('Os seguimentos acima PODEM FORMAR um triângulo!')

else:
    print('Os seguimentos acima NÃO PODEM FORMAR um triângulo!')
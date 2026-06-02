import math
from cmath import cos

angulo = int(input('Digite o  valor do ângulo: '))
seno = math.sin(math.radians(angulo))
tg = math.tan(math.radians(angulo))
cos = math.cos(math.radians(angulo))
print('-' * 40)
print('O valor do SENO de {} é {:.2f}'.format(angulo, seno))
print('O valor do COSSENO de {} é {:.2f}'.format(angulo, cos))
print('O valor da TANGENTE de {} é {:.2f}'.format(angulo, tg))
print('-' * 40)

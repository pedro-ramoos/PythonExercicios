#usuário tenta advinhar o número aleatório escolhido pela maquina
import random

print('DESAFIO TENTE ACERTAR O NÚMERO ALEATÓRIO!')
print('='*40)
num_u = int(input('Digite um número: '))
numero = random.randint(1, 50)

if num_u == numero:
    print(f'Parabéns você acertou o número! \n O número sorteado foi {numero} ')
else:
    print(f'Você errou... Não foi dessa vez!O número sorteado foi: {numero} ')

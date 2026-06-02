sal = int(input('Qual salário do funcionário? '))
if sal > 1250:
    aum = (sal * 0.10) + sal
else:
    aum = (sal * 0.15) + sal
print(f'Quem ganhava R${sal:.2f} agora vai ganhar R${aum:.2f}')
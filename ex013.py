salario = float(input('Qual seu salário atual?: '))
aumento = salario * 0.15
novosalario = salario + aumento
print('>' * 40)
print('Você recebeu um aumento de 15%! 🎉')
print('Salário novo: R${:.2f}'.format(novosalario))
print('Salário antigo: R${:.2f}'.format(salario))
print('Aumento: R${:.2f}'.format(aumento))
print('>' * 40)
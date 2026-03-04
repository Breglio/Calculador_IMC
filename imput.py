altura = input('digite a sua altura:')
sexo = input('digite h para homem e m para mulheres:')

alt = eval(altura)

if sexo == 'h':
    peso = (72.7 * alt) - 58
else:
    peso = (62.1 * alt) - 44.7

print('o Peso ideal é', peso)
""" 
Crie uma função que calcule a idade de uma pessoa em dias, baseada no ano de nascimento.
"""
from datetime import date
def dia_idade(ano):
    hoje = date.today()
    ano_atual = hoje.year
    anos_vivo = ano_atual - ano
    dias = anos_vivo * 365
    return dias

while True:
    ano = input('Insira o ano de nascimento: ')
    try:
        ano = int(ano)
        break
    except:
        print('Insira um ano válido!')

dias = dia_idade(ano)


print(f"Você tem {dias} dias de idade!!")
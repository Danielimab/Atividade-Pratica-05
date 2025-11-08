""" 
Crie uma função que calcule a gorjeta a ser deixada em um restaurante, baseada no valor total da conta e na porcentagem de gorjeta desejada. Calcula o valor da gorjeta baseado no total da conta e na porcentagem desejada.
Parâmetros: valor_conta (float): O valor total da conta porcentagem_gorjeta (float): A porcentagem da gorjeta (ex: 15 para 15%)
Retorna: float: O valor da gorjeta calculada
"""

def gorjeta(total, porcentagem):
    capile = total * (porcentagem/100)
    return capile

while True:
    conta = input('Conta: ')
    porcentagem = input('Quantos pocentos deseja pagar de gorjeta: ')
    try:
        conta = float(conta)
        porcentagem = float(porcentagem)
        break
    except:
        print('Insira o valor corretamente!!')

pagar = gorjeta(conta, porcentagem)
print(f"O valor a ser pago de gorjeta é R$ {pagar:.2f}")
    
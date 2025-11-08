""" 
Crie um programa que receba o preço original de um produto e um percentual de desconto, realizando o cálculo do preço final após a aplicação do desconto. Requisitos:
Permitir que o usuário informe o preço do produto e o percentual de desconto.
Utilizar operações matemáticas para calcular o valor do desconto e o preço final.
Exibir o preço final com duas casas decimais para garantir precisão. Entrada esperada: preço do produto (exemplo: 250.75) e o percentual de desconto (exemplo: 10).
"""
def desconto(preco_prod, percentual):
    valor_desc = preco_prod * (percentual/100)
    novo_preco = preco_prod - valor_desc
    return novo_preco


while True:
    preco_prod = input('Insira o preço do produto: ')
    percentual = input('Insira o persentual de desconto: ')
    
    try:
        preco_prod = float(preco_prod)
        percentual = float(percentual)
        break
    except:
        print('ERROR, Insira um valor válido!')

valor = desconto(preco_prod, percentual)

print(f'O produto de valor R$ {preco_prod:.2f} com desconto de {percentual}%\nO valor a ser pago é R$ {valor:.2f}')

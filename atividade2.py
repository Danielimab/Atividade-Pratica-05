""" 
Crie uma função que verifique se uma palavra ou frase é um palíndromo (lê-se igual de trás para frente, ignorando espaços e pontuação). Se o resultado é True, responda “Sim”, se o resultado for False, responda “Não”.
"""
import re
def palindromo(palavra):
    if palavra == palavra[::-1]:
        return True
    else:
        return False
    
palavra = input('palavra: ')

texto_sem_pontuacao = re.sub(r'[^\w\s]', '', palavra)


resp = palindromo(texto_sem_pontuacao)

if resp == True:
    print('Sim')
else:
    print('Não')
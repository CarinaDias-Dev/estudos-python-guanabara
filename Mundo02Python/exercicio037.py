"""Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão: 1-para binário 2-para octal 3-para hexadecimal"""

from rich import print

print('-'*40)
print(f'{"CONVERSOR DE NÚMEROS": ^40}')
print('-'*40)

numero = int(input('Digite um número inteiro: '))

"""while True:
    try:
        numero = int(input('Digite um número inteiro: '))
        if numero < 0:
            print('[red]ERRO: Número não pode ser NEGATIVO![/]')
        else:
            break
    except ValueError:
        print('[red]ERRO: Valor inválido![/]')"""

print('''[blue]Escolha a base para conversão:
 [ 1 ] converter para BINÁRIO
 [ 2 ] converter para OCTAL
 [ 3 ] converter para HEXADECIMAL[/]''')

while True:
    try:
        opção = int(input('Escolha a opção: '))
        if opção <= 0 or opção > 3:
            print('ERRO: Opção inválida!')
        break
    except ValueError:
        print('ERRO: Valor inválido!')

if opção == 1:
    print(f'{numero} convertido para BINÁRIO fica igual a {bin(numero)[2:]}')
elif opção == 2:
    print(f'{numero} convertido para OCTAL fica igual a {oct(numero)[2:]}')
elif opção == 3:
    print(f'{numero} convertido para HEXADECIMAL fica igual a {hex(numero)[2:]}')

print('FIM DO PROGRAMA! VOLTE SEMPRE!')
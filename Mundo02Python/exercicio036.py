"""Programa para aprovar o empréstimo bancário para a compra de uma casa.
O programa vai perguntar o valor da casa,o salário do comprador e em quantos anos ele vai pagar.
calcular o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o emprestimo será negado."""

from time import sleep
from rich import print

print(f'{"BANCO DIA$":=^40}')

print('Atenção para a entrada de dados a seguir!')
sleep(0.5)
while True:
    try:
        imovel = float(input('Valor do imóvel R$'))
        if imovel <= 0:
            print('[red]ERRO: Valor não pode ser [0 ou NEGATIVO]![/]')
        else:
            break
    except ValueError:
            print('[red]ERRO: Valor invalido![/]')
while True:
    try:
        salario = float(input('O salário do comprador: R$'))
        if salario <= 0:
            print('[red]ERRO: Valor não pode ser [0 ou NEGATIVO]![/]')
        else: 
            break
    except ValueError:
            print('[red]ERRO: Valor invalido![/]')
while True:
    try:
        entrada = float(input('O valor de entrada: R$'))
        if entrada < 0:
            print('[red]ERRO: Valor não pode ser NEGATIVO![/]')
        else:
            break
    except ValueError:
        print('[red]ERRO: Valor invalido![/]')
    
    
while True:
    try: 
        anos = int(input('Em quantos anos você deseja pagar o emprestimo? '))
        if anos <= 0:
            print('[red]ERRO: Tempo não pode ser [0 ou NEGATIVO]![/]')
        else:
            break
    except ValueError:
         print('[red]ERRO: Valor informado inválido![/]')

limite_parcela = salario * 0.30
saldo_dev = imovel - entrada
meses = anos * 12
amortizacao = saldo_dev / meses
taxa_anual = 0.10
juros_mensal = (1 + taxa_anual) ** (1 / 12) - 1


print(f'Para pagar um imóvel de R${imovel:.2f} em {anos} anos')
print(f'Com entrada no valor de R${entrada:.2f}.\nO valor a ser financiado é R${saldo_dev:.2f}')
print(f'Limite de parcela (30% do salário): R${limite_parcela:.2f}')

print(f'As parcelas serão:')
print('=-'*20)
parcela = 0
while meses > 0:
    juros_mes = saldo_dev * juros_mensal
    prestacao = amortizacao + juros_mes
    saldo_dev -= amortizacao
    parcela += 1
    meses -= 1
    print(f'[blue]{parcela: >4}º parcela: R${prestacao:.2f}[/]')


status = 'EMPRESTIMO APROVADO!' if prestacao < limite_parcela else 'REPROVADO! ACIMA DO LIMITE'
print(status)

"""Crie um programa que simule um caixa de supermercado. O programa deve:

Ter uma função registar_produtos() que usa um ciclo para pedir o preço de vários produtos até o utilizador digitar 0.
Esta função deve devolver o valor total da compra.

Ter uma função aplicar_pagamento(total) que recebe o valor da compra, 
pede ao utilizador o dinheiro entregue e calcula o troco.

O programa principal deve coordenar as duas: primeiro chama o registo e depois passa o resultado para o pagamento."""


def registar_produtos():
    total = 0
    preco = float(input("Qual é o preço do produto?"))

    while preco!=0:
        total += preco
        preco = float(input("Qual é o preço do produto? "))
    
    return total

def aplicar_pagamento(a):
    troco = 0
    while troco < 0:
        print(f"Tens de pagar, {a} euros")
        pagamento = float(input("Pagamento: "))
        troco = pagamento - a

    return troco

print("Bem vindo a caixa de supermercado")

precoTotal = registar_produtos()
trocoDado = aplicar_pagamento(precoTotal)

print(precoTotal)
print(trocoDado)
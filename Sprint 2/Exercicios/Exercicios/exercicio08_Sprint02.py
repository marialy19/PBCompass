"""
Escreva uma função que recebe um número variável de parâmetros não nomeados e um número variado de parâmetros nomeados 
e imprime o valor de cada parâmetro recebido.

Teste sua função com os seguintes parâmetros:

(1, 3, 4, 'hello', parametro_nomeado='alguma coisa', x=20)
"""

def func(*parametro_nao_nomeado, **parametro_nomeado):

    for arg in parametro_nao_nomeado:
        print(arg)
    
    for arg in parametro_nomeado.values():
        print(arg)

func(1, 3, 4, 'hello', parametro_nomeado='alguma coisa', x=20)
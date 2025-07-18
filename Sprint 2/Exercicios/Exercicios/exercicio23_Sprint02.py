"""
A função calcular_valor_maximo deve receber dois parâmetros, chamados de operadores e operandos. 
Em operadores, espera-se uma lista de caracteres que representam as operações matemáticas suportadas (+, -, /, *, %), 
as quais devem ser aplicadas à lista de operadores nas respectivas posições. 
Após aplicar cada operação ao respectivo par de operandos, a função deverá retornar o maior valor dentre eles.

Veja o exemplo:

Entrada

operadores = ['+','-','*','/','+']
operandos  = [(3,6), (-7,4.9), (8,-8), (10,2), (8,4)]


Aplicar as operações aos pares de operandos

[ 3+6 , -7-4.9, 8*-8 , 10/2 , 8+4 ] 

Obter o maior dos valores

12

Na resolução da atividade você deverá aplicar as seguintes funções:

max

zip

map
"""

def calcular_valor_maximo(operadores,operandos) -> float:

    operacoes = tuple(zip(operadores, operandos))
    
    resultados = tuple(map(lambda operacoes : operacoes[1][0] + operacoes[1][1] if operacoes[0] == '+' else operacoes[1][0] - operacoes[1][1] if operacoes[0] == '-' else operacoes[1][0] / operacoes[1][1] if operacoes[0] == '/' else operacoes[1][0] * operacoes[1][1] if operacoes[0] == '*' else operacoes[1][0] % operacoes[1][1] if operacoes[0] == '%' else 0, operacoes))
    
    maior_resultado = max(resultados)
    
    return maior_resultado

x = ['+','-','*','/','+']
y  = [(3,6), (-7,4.9), (8,-8), (10,2), (8,4)]

print(calcular_valor_maximo(x,y))
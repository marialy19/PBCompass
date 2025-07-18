"""
Um determinado sistema escolar exporta a grade de notas dos estudantes em formato CSV. 
Cada linha do arquivo corresponde ao nome do estudante, acompanhado de 5 notas de avaliação, no intervalo [0-10]. 
É o arquivo estudantes.csv de seu exercício.

Precisamos processar seu conteúdo, de modo a gerar como saída um relatório em formato textual contendo as seguintes informações:

Nome do estudante

Três maiores notas, em ordem decrescente

Média das três maiores notas, com duas casas decimais de precisão

O resultado do processamento deve ser escrito na saída padrão (print), ordenado pelo nome do estudante e obedecendo 
ao formato descrito a seguir:

Nome: <nome estudante> Notas: [n1, n2, n3] Média: <média>

Exemplo:

Nome: Maria Luiza Correia Notas: [7, 5, 5] Média: 5.67

Nome: Maria Mendes Notas: [7, 3, 3] Média: 4.33

Em seu desenvolvimento você deverá utilizar lambdas e as seguintes funções:

round

map

sorted
"""
import csv

with open('estudantes.csv') as estudantes:
    leitor = csv.reader(estudantes)
    conteudo = list(leitor)

for l in range(len(conteudo)):
    for n in range(len(conteudo[l])):
        if conteudo[l][n] in ('1', '2', '3', '4', '5', '6', '7', '8', '9', '10'):
            conteudo[l][n] = int(conteudo[l][n])

conteudo.sort()

lista_sort = []

for n in range(len(conteudo)):
    organizacao = sorted(conteudo[n],key=lambda conteudo : (isinstance(conteudo,int), conteudo),reverse=True)
    lista_sort.append(organizacao)

for n in range(len(lista_sort)):
    media =  list(map(lambda lista_sort : (lista_sort[0] + lista_sort[1] + lista_sort[2])/3, lista_sort))
    print(f'Nome: {lista_sort[n][5]} Notas: [{lista_sort[n][0]}, {lista_sort[n][1]}, {lista_sort[n][2]}] Média: {round(media[n],2)}')
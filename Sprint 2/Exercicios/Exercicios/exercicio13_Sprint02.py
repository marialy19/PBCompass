"""
Calcule o valor mínimo, valor máximo, valor médio e a mediana da lista gerada na célula abaixo:

import random

random_list = random.sample(range(500), 50)


mediana = 0
media = 0
valor_minimo = 0
valor_maximo = 0

Importante: Esperamos que você utilize as funções abaixo em seu código:

random

max

min

sum
"""
#%%
import random
import statistics

random_list = random.sample(range(500), 50)

random_list.sort()

mediana = statistics.median(random_list)

media = sum(random_list)/50
valor_minimo = min(random_list)
valor_maximo = max(random_list)

print(random_list[25] + random_list[26])
print(f'Media: {media}, Mediana: {mediana}, Mínimo: {valor_minimo}, Máximo: {valor_maximo}')
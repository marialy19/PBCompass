#%%
# Extraindo dados do arquivo csv em uma lista
with open('actors.csv') as atores:

    actors = []

    for linhas in atores:

        linha = list(linhas.strip().split(","))
        actors.append(linha)

# Tratando dados errados da lista
del actors[0]
del actors[4][1]
actors[4][0] = "Robert Downey Jr."

# Tratando dados string para float na lista
for l in range(len(actors)):
    actors[l][5] = float(actors[l][5])
    for n in range(1,4):
            actors[l][n] = float(actors[l][n])

# Verificando lista
print(actors)

#%%
# Etapa 1
# Extraindo dados do numero de filmes de todos os atores
atores_num_filmes = []

for l in range(len(actors)):
     atores_num_filmes.append(actors[l][2])

# Extraindo qual o maior numero de filmes
maior_num_filmes = max(atores_num_filmes)

# Extraindo qual o ator com o maior numero de filmes
index_ator = atores_num_filmes.index(max(atores_num_filmes))
ator_maior_num_filmes = actors[index_ator][0]

# Criando e escrevendo no arquivo 1
with open('Etapa1.txt','w') as etapa1:
    print(f"Ator com o maior numero de filmes: {ator_maior_num_filmes}, com um total de {maior_num_filmes} filmes.", file=etapa1)

#%%
# Etapa 2
# Extraindo receitas de bilheterias dos filmes
filmes_gross = []

for l in range(len(actors)):
     filmes_gross.append(actors[l][5])

# Calculando media das receitas
media_gross = sum(filmes_gross) / len(filmes_gross)

# Criando e escrevendo no arquivo 2
with open('Etapa2.txt','w') as etapa2:
     print(f"Media de receita de bilheteria bruta dos principais filmes: {media_gross}.", file=etapa2)
# %%
# Etapa 3
# Extraindo medias de bilheteria
avg_per_movie = []

for l in range(len(actors)):
     avg_per_movie.append(actors[l][3])

# Extraindo maior media de bilheteria
maior_avg_per_movie = max(avg_per_movie)

# Extraindo nome do ator com maior media
index_ator = avg_per_movie.index(max(avg_per_movie))
ator_maior_avg = actors[index_ator][0]

# Criando e escrevendo no arquivo 3
with open('Etapa3.txt','w') as etapa3:
    print(f"Ator com a maior media de receita de bilheteria por filme: {ator_maior_avg}.", file=etapa3)
# %%
# Etapa 4
# Extraindo todos os filmes
todos_filmes = []

for m in range(len(actors)):
     todos_filmes.append(actors[m][4])

todos_filmes = sorted(todos_filmes)

# Criando lista sem repetições
filmes = set(todos_filmes)
filmes = sorted(filmes)

# Criando lista com os nomes dos filmes e seus respectivos numeros de repeticao
filmes_contados = []

for m in filmes:
     filme_contado = []

     filme_quant = todos_filmes.count(m)

     filme_contado.append(m)
     filme_contado.append(filme_quant)

     filmes_contados.extend([filme_contado])

filmes_contados = sorted(filmes_contados, key=lambda n : n[1], reverse=True)

# Criando e escrevendo no arquivo 4
with open('Etapa4.txt','w') as etapa4:
     for m in range(len(filmes)):
          print(f"{m+1} - O filme {filmes_contados[m][0]} aparece {filmes_contados[m][1]} vez(es) no dataset.", file=etapa4)
# %%
# Etapa 5
# Extraindo nomes e total gross dos atores
nome_ator = []
total_gross = []

for m in range(len(actors)):
     nome_ator.append(actors[m][0])
     total_gross.append(actors[m][1])

# Juntando as listas de nomes e total gross, e organizando em ordem decrescente
atores_total_gross = zip(nome_ator, total_gross)
atores_total_gross = sorted(atores_total_gross, key=lambda n : n[1], reverse=True)

# Criando e escrevendo no arquivo 5
with open('Etapa5.txt','w') as etapa5:
     for m in range(len(atores_total_gross)):
          print(f"{atores_total_gross[m][0]} - {atores_total_gross[m][1]}", file=etapa5)
# %%

import pandas as pd
import matplotlib.pyplot as plot

tours = pd.read_csv('csv_limpo.csv')

# Q1
# Extraindo as medias de faturamento bruto por artista em uma tabela
media_gross = tours.groupby('Artist')['Actual gross'].mean()
# Extraindo as frequencias de aparecimento dos artistas
freq_artist = tours['Artist'].value_counts()

artista_media_fat = pd.merge(freq_artist, media_gross, on='Artist', how='inner').head(1)

# Q2
# Extraindo tours que aconteceram dentro de um ano
turnes_um_ano = tours[tours['Start year'] == tours['End year']]
# Extraindo tous com a maior media de faturamento bruto entre as tours selecionadas
maior_media_gross = turnes_um_ano.groupby('Tour title')['Actual gross'].mean().sort_values(ascending=False).head(1)

# Q3
# Extraindo colunas necessarias
shows_mais_lucrativos = tours[['Tour title', 'Adjustedgross (in 2022 dollars)', 'Shows']]

# Calculando os shows mais lucrativos (média do faturamento pelo número de shows da turne)
shows_mais_lucrativos['Show_mais_lucrativo'] = shows_mais_lucrativos['Adjustedgross (in 2022 dollars)'] / shows_mais_lucrativos['Shows']

# Deletando colunas desnecessarias
shows_mais_lucrativos = shows_mais_lucrativos.drop(columns=['Adjustedgross (in 2022 dollars)', 'Shows'])

# Ordenando os resultados
shows_mais_lucrativos = shows_mais_lucrativos.sort_values(by='Show_mais_lucrativo', ascending=False).head(3)

# Criando arquivo com as respostas

with open('respostas.txt', 'w') as respostas:
    print(f"Q1: \n\n--- {artista_media_fat} \n\n Q2: \n\n --- {maior_media_gross} \n\n Q3: \n\n --- {shows_mais_lucrativos}", file=respostas)

# Q4
# Extraindo a soma de faturamento bruto por artista em uma tabela
soma_gross = tours.groupby('Artist')['Actual gross'].sum()

# Descobrindo que é a artista com maior número de aparições e total de faturamento bruto
artista_soma_fat = pd.merge(freq_artist, soma_gross, on='Artist', how='inner').head(1)

# Extraindo dados da artista
artista_anos = tours[(tours['Artist'] == 'Taylor Swift')]
artista_anos = artista_anos[['Actual gross', 'Start year']]

# Criando o gráfico de linhas com o faturamento por ano da turnê
artista_anos.plot.line(x='Start year', y='Actual gross')
plot.show()

# Q5
# Extraindo colunas necessarias
artistas_mais_shows = tours[['Artist', 'Shows']]

# Calculando soma dos shows por artista
artistas_mais_shows = artistas_mais_shows.groupby('Artist')['Shows'].sum()

# Extraindo quais as 5 artistas com mais shows
artistas_mais_shows = artistas_mais_shows.sort_values(ascending=False).head(5)

# Criando grafico mostrando as 5 artistas com mais shows
artistas_mais_shows.plot.bar(x='Artist', y='Shows')
plot.show()
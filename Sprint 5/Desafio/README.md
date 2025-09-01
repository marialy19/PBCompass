# Etapas do Desafio da Sprint 5


## Questionamentos

 - Para o desafio final, após analisar os dados em geral sobre filmes e séries, fiz a escolha dos questionamentos a seguir para análise:

    - Entre os filmes de comédia que possuem o português como língua original, qual a proporção entre filmes que são classificados como para adultos e os outros? Quais tem mais popularidade?

    - Entre os filmes de animação que possuem o português como língua original, a criação destes e dua popularidade cresceu ou diminuiu com o passar dos anos?

    - Entre as atrizes que participaram de filmes de comédia, quais participaram de mais filmes com maior popularidade? 


1. [Etapa 1](./Etapa%201/desafio_sprint5_etapa_1.py)

    Primeiramente foi feita a importação das bibliotecas Pandas e Boto3.

    Por meio do código a seguir, foi feita a leitura dos arquivos CSV.

    ```
    df_movies = pd.read_csv('movies.csv', sep='|')

    df_series = pd.read_csv('series.csv', sep='|')
    ```

    E então, foi feito o teste para checar se os DataFrames foram preenchidos e entender melhor as bases de dados recebidas.

    Resultado da execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(1).png)
    ![Imagem de Execução](../Evidências/Evidencia%20(2).png)

    Após isso, foi feita a conexão com a interface S3 por meio do Boto3. COm a interface definida, seguiu-se para o próximo passo: foi criado um Bucket, nomeado 'data-lake-hemily', e foi feito o upload dos arquivos CSV em diferentes pastas do novo Bucket.

    ```
    s3_client.create_bucket(Bucket='data-lake-hemily')

    s3_client.upload_file('movies.csv', 'data-lake-hemily', 'Raw/Local/CSV/Movies/2025/08/26/movies.csv')

    s3_client.upload_file('series.csv', 'data-lake-hemily', 'Raw/Local/CSV/Series/2025/08/26/series.csv')
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(3).png)

2. [Etapa 2](./Etapa%202/Desafio_Sprint5_Etapa_2.ipynb)

    Para a etapa 2, foram utilizadas as bibliotecas Pandas, Boto3, Requests, Json, Math e TMDBV3API.

    Utilizei o código a seguir para descobrir o ID dos gêneros de comédia e animação.

    ```
    genre = Genre()

    genres = genre.movie_list()

    for genero in genres:
    print(genero, genero['id'])
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(4).png)

    Armazenei, então, os IDs dos gêneros requeridos. Após isso defini a função filmes_por_genero, a qual faz a procura de filmes de um gênero específico em um número de páginas especificado na chamada da função. 
    
    A função extrai os dados do filmes e os armazena em uma lista. Afinal, quando o número de páginas for completado, esta lista é retornada.

    Segue o código da função:

    ```
    def filmes_por_genero(genero_id, total_paginas):
    # lista vazia
    filmes = []

    # ciclo for, no qual os dados da TMDB são extraídos a partir do gênero, entre o número de páginas especificado.
    for pagina in range(1, total_paginas + 1):
        url = f"https://api.themoviedb.org/3/discover/movie?api_key={api_key}&language=pt-BR&with_genres={genero_id}&sort_by=popularity.desc&page={pagina}"
        response = requests.get(url)
        data = response.json()

        # se não tiver mais resultados, o ciclo se quebra
        if "results" not in data or not data["results"]:
        break

        # adiciona a lista filmes os resultados da extração de dados da página
        filmes.extend(data["results"])

    return filmes
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(5).png)

    Depois, realizei a extração dos filmes de comédia da TMDB por meio da chamada da função anterior, e coloquei os dados recebidos em um DF para melhor manipulação.

    ```
    comedia_filmes = filmes_por_genero(comedia_id, total_paginas=500)

    df_comedia = pd.DataFrame(comedia_filmes).drop_duplicates(subset="id").reset_index(drop=True)
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(6).png)

    Então, fiz com que permanecessem no DF somente filmes com a língua portuguesa como original, pois a análise que farei com base nos dados do TMDB utilizará somente estes filmes.

    ```
    df_comedia = df_comedia[(df_comedia['original_language'] == 'pt')]
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(7).png)

    Depois, realizei a extração dos filmes de animação da TMDB por meio da chamada da função anterior, e coloquei os dados recebidos em um DF para melhor manipulação.

    ```
    animacao_filmes = filmes_por_genero(animacao_id, total_paginas=500)

    df_animacao = pd.DataFrame(animacao_filmes).drop_duplicates(subset="id").reset_index(drop=True)
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(8).png)

    Então, fiz com que permanecessem no DF somente filmes com a língua portuguesa como original, pois a análise que farei com base nos dados do TMDB utilizará somente estes filmes.

    ```
    df_animacao = df_animacao[(df_animacao['original_language'] == 'pt')]
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(9).png)

    A seguir, juntei os DataFrames em um só:

    ```
    df_filmes = pd.concat([df_animacao, df_comedia], axis=0).drop_duplicates(subset="id").reset_index(drop=True)
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(10).png)

    Para finalizar o desafio, realizei então o armazenamento dos dados em arquivos JSON por meio do código a seguir:

    ```
    # Quantidade máxima de filmes por arquivo
    arquivos_quant = 100

    # Cálculo da quantidade de arquivos que serão criados
    partes_quant = math.ceil(len(df_filmes) / arquivos_quant)

    # Neste ciclio, os dados dos filmes serão armazenados em arquivos JSON, com no máximo 100 registros cada
    for i in range(partes_quant):
        start = i * arquivos_quant
        end = start + arquivos_quant
        chunk = df_filmes.iloc[start:end]

        filename = f"filmes_{i+1}.json"

        chunk.to_json(filename, orient="records", force_ascii=False, indent=4)
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia%20(11).png)

    Foi, então, feito o upload dos arquivos JSON ao Bucket 'data-lake-hemily' por meio do código a seguir:

    ```
    for i in range(partes_quant):
        filename = f"filmes_{i+1}.json"
        s3_client.upload_file(filename, 'data-lake-hemily', f'Raw/TMDB/JSON/2025/08/29/{filename}')
    ```

    Execução:
    ![Imagem de Execução](../Evidências/Evidencia%20(12).png)
# Etapas do Desafio da Sprint 6


1. [Etapa 1](./Etapa%201/desafio_sprint6_etapa1.py)

    Primeiramente foi feita a importação das bibliotecas Pandas e Boto3.

    Por meio do código a seguir, foi feita a leitura do arquivo CSV, e então foi feita a filtragem do DataFrame a fim de que contenha somente os dados necessários para a futura análise (atrizes de filme de comédia):

    ```
    # Leitura do CSV
    df_movies = pd.read_csv('movies.csv', sep='|')

    # Filtragem dos dados
    df_filtro = df_movies[(df_movies['generoArtista'] == 'actress') & (df_movies['genero'] == 'Comedy')]

    # Retirada de dados duplicados
    df_filtro = df_filtro[~df_filtro['id'].duplicated(keep=False)]
    ```

    Após isso, o Dataframe resultando foi escrito em um novo CSV:

    ```
    with open('movies_filter.csv', 'w') as f:
        df_filtro.to_csv(f, index=False)
    ```

    Resultado da execução dos códigos anteriores:

    ![Imagem de Execução](../Evidências/Evidencia1.png)

    A seguir, foi feito o puload do arquivo CSV ao Bucket S3 do Data Lake:

    ```
    s3_client.upload_file('movies_filter.csv', 'data-lake-hemily', 'Raw/Local/CSV/Movies/2025/09/11/movies.csv')
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia2.png)


2. [Etapa 2](./Etapa%202/desafio_sprint6_etapa2.py)

    Para a etapa 2, foi utilizada a biblioteca Boto3 e o Spark.

    Utilizei o código a seguir para tranformar o arquivo CSV criado na etapa anterior em um novo arquivo Parquet.

    ```
    # Extraindo o conteúdo do CSV em um DF
    df = spark.read.csv(caminho_csv, header=True, inferSchema=True)

    # Escrevendo arquivo Parquet
    df.write.parquet(caminho_parquet)
    ```

    A seguir, fiz o mesmo com os arquivos JSON provindos do TMDB:

    ```
    # Extraindo conteúdo dos JSONs em um arquvio Parquet
    df_json = spark.read.option("multiline", True).json("json/*.json")

    # Alterando caminho para salvar o arquivo
    caminho_parquet = 'tmdb.parquet'

    # Escrevedo o arquivo Parquet 
    df_json.write.mode("overwrite").parquet(caminho_parquet)
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia3.png)

    Depois, fiz o upload dos arquivos Parquet para o Bucket S3:

    ```
    s3_client.upload_file('/content/movies.parquet/part-00000-9a2d14df-e636-42a0-95d6-0569d484ac95-c000.snappy.parquet', 'data-lake-hemily', 'Trusted/Local/Parquet/Movies/2025/09/11/movies.parquet')

    s3_client.upload_file('/content/tmdb.parquet/part-00000-09a0da23-de02-4276-a0d3-e98abbe7c1b8-c000.snappy.parquet', 'data-lake-hemily', 'Trusted/TMDB/Parquet/Movies/2025/09/11/movies_1.parquet')

    s3_client.upload_file('/content/tmdb.parquet/part-00001-09a0da23-de02-4276-a0d3-e98abbe7c1b8-c000.snappy.parquet', 'data-lake-hemily', 'Trusted/TMDB/Parquet/Movies/2025/09/11/movies_2.parquet')
    ```

    Execução:

    ![Imagem de Execução](../Evidências/Evidencia4.png)
# Desafio da Sprint 7


Primeiramente foi feita a importação da biblioteca Boto3 e foi criada a sessão Spark.

![Imagem de Execução](../Evidências/Evidencia%20(8).png)

A seguir, os dados dos arquivos Parquet da camada Trusted foram armazenados em Dataframes por meio do código:

```
df_actors = spark.read.parquet("movies.parquet", inferSchema=True, header=True)

df2 = spark.read.parquet("movies_1.parquet", inferSchema=True, header=True)

df3 = spark.read.parquet("movies_2.parquet", inferSchema=True, header=True)
```

Resultado da execução:

![Imagem de Execução](../Evidências/Evidencia%20(7).png)

Foram, então, retiradas as colunas que não serão necessárias para as análises finais.

Código:

```
df_actors = df_actors.drop('anoLancamento', 'tempoMinutos', 'personagem', 'anoNascimento', 'anoFalecimento', 'profissao', 'titulosMaisConhecidos')
df2 = df2.drop('backdrop_path', 'overview', 'poster_path', 'video')
df3 = df3.drop('backdrop_path', 'overview', 'poster_path', 'video')
```

Resultado da execução:

![Imagem de Execução](../Evidências/Evidencia%20(6).png)

Ademais, foram renomeadas as colunaspara que, após ser feito o Full Join dos DFs df3 e df2, as colunas possam ser mescladas sem erros. 

```
df3_renamed = df3.withColumnRenamed("adult", "adult_df3") \
                 .withColumnRenamed("genre_ids", "genre_ids_df3") \
                 .withColumnRenamed("original_language", "original_language_df3") \
                 .withColumnRenamed("original_title", "original_title_df3") \
                 .withColumnRenamed("popularity", "popularity_df3") \
                 .withColumnRenamed("release_date", "release_date_df3") \
                 .withColumnRenamed("title", "title_df3") \
                 .withColumnRenamed("vote_average", "vote_average_df3") \
                 .withColumnRenamed("vote_count", "vote_count_df3")
```

Então, foi feito o Full Join entre os Dataframes.

```
df = df2.join(df3_renamed, on=['id'], how='outer')
```

Resultado da execução:

![Imagem de Execução](../Evidências/Evidencia%20(5).png)

Foi, então, utilizada a função coalesce para mesclar as colunas duplicadas, provindas do Join dos DFs, selecionando os dados não nulos. 

```
df_movies = df.select(
    coalesce(col("adult"), col("adult_df3")).alias("adult"),
    coalesce(col("genre_ids"), col("genre_ids_df3")).alias("genre_ids"),
    coalesce(col("original_language"), col("original_language_df3")).alias("original_language"),
    coalesce(col("original_title"), col("original_title_df3")).alias("original_title"),
    coalesce(col("popularity"), col("popularity_df3")).alias("popularity"),
    coalesce(col("release_date"), col("release_date_df3")).alias("release_date"),
    coalesce(col("title"), col("title_df3")).alias("title"),
    coalesce(col("vote_average"), col("vote_average_df3")).alias("vote_average"),
    coalesce(col("vote_count"), col("vote_count_df3")).alias("vote_count"),
    col("id")
)
```

Foi feita a retirada de filmes com zero votos.

```
df_movies = df_movies.filter(df_movies['vote_count'] > 0)
```

Resultado da execução:

![Imagem de Execução](../Evidências/Evidencia%20(4).png)

Os dados foram então armazenados em arquivos Parquet.

```
caminho_parquet = 'movies_refined.parquet'
df_movies.write.parquet(caminho_parquet)

df_actors.write.parquet('actors.parquet')
```

Resultado da execução:

![Imagem de Execução](../Evidências/Evidencia%20(3).png)

O upload dos arquivos foi feito por meio do Boto3.

```
s3_client.upload_file('/content/movies_refined.parquet/part-00000-997e88b0-d1d5-4210-ada1-98ed140f3b2a-c000.snappy.parquet', 'data-lake-hemily', 'Refined/Parquet/Movies/2025/09/24/movies_refined.parquet')

s3_client.upload_file('/content/actors.parquet/part-00000-3b0b2677-b335-4df9-9a3a-f8aa8ca7677f-c000.snappy.parquet', 'data-lake-hemily', 'Refined/Parquet/Actors/2025/09/24/actors_refined.parquet')
```

Resultado da execução:

![Imagem de Execução](../Evidências/Evidencia%20(2).png)

Afinal, por meio de um Crawler, foi feito o upload do Schema das tabelas ao AWS Glue:

![Imagem de Execução](../Evidências/Evidencia%20(1).png)
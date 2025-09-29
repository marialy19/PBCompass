"""
!pip install boto3

!apt-get update -qq > /dev/null
!apt-get install openjdk-17-jdk-headless -qq > /dev/null
!wget -q https://dlcdn.apache.org/spark/spark-4.0.0/spark-4.0.0-bin-hadoop3.tgz
!tar xf spark-4.0.0-bin-hadoop3.tgz
!pip install -q findspark

# Definindo variáveis de ambiente
import os
os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-17-openjdk-amd64"
os.environ["SPARK_HOME"] = "/content/spark-4.0.0-bin-hadoop3"
"""
# Importação da biblioteca findspark
import findspark
findspark.init('spark-4.0.0-bin-hadoop3')

# importanto bibliotecas

import boto3

from pyspark import SparkContext, SQLContext

from pyspark.sql.functions import *

# Iniciando sessão
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Laboratorio").getOrCreate()

# lendo dados em dataframes

df_actors = spark.read.parquet("movies.parquet", inferSchema=True, header=True)

df2 = spark.read.parquet("movies_1.parquet", inferSchema=True, header=True)

df3 = spark.read.parquet("movies_2.parquet", inferSchema=True, header=True)

# retiando colunas que não serão utilizadas na análise

df_actors = df_actors.drop('anoLancamento', 'tempoMinutos', 'personagem', 'anoNascimento', 'anoFalecimento', 'profissao', 'titulosMaisConhecidos')
df2 = df2.drop('backdrop_path', 'overview', 'poster_path', 'video')
df3 = df3.drop('backdrop_path', 'overview', 'poster_path', 'video')

# renomeando colunas do df3 para que, após fazer o join, as colunas possam ser mescladas

df3_renamed = df3.withColumnRenamed("adult", "adult_df3") \
                 .withColumnRenamed("genre_ids", "genre_ids_df3") \
                 .withColumnRenamed("original_language", "original_language_df3") \
                 .withColumnRenamed("original_title", "original_title_df3") \
                 .withColumnRenamed("popularity", "popularity_df3") \
                 .withColumnRenamed("release_date", "release_date_df3") \
                 .withColumnRenamed("title", "title_df3") \
                 .withColumnRenamed("vote_average", "vote_average_df3") \
                 .withColumnRenamed("vote_count", "vote_count_df3")

df = df2.join(df3_renamed, on=['id'], how='outer')

# seleciona o dado que não esteja nulo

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

# retira filmes que possuem zero votos

df_movies = df_movies.filter(df_movies['vote_count'] > 0)

# armazena dados em arquivos parquet

caminho_parquet = 'movies_refined.parquet'
df_movies.write.parquet(caminho_parquet)

df_actors.write.parquet('actors.parquet')

# upload dos arquivos parquet ao bucket S3

s3_client = boto3.client('s3',
   aws_access_key_id='chave',
   aws_secret_access_key='chave',
   aws_session_token='chave',
   region_name='us-east-1'
)

s3_client.upload_file('/content/movies_refined.parquet/part-00000-997e88b0-d1d5-4210-ada1-98ed140f3b2a-c000.snappy.parquet', 'data-lake-hemily', 'Refined/Parquet/Movies/2025/09/24/movies_refined.parquet')

s3_client.upload_file('/content/actors.parquet/part-00000-3b0b2677-b335-4df9-9a3a-f8aa8ca7677f-c000.snappy.parquet', 'data-lake-hemily', 'Refined/Parquet/Actors/2025/09/24/actors_refined.parquet')
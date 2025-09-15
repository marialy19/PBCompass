# Instalando dependências
# !apt-get update -qq > /dev/null
# !apt-get install openjdk-17-jdk-headless -qq > /dev/null
# !wget -q https://dlcdn.apache.org/spark/spark-4.0.0/spark-4.0.0-bin-hadoop3.tgz
#!tar xf spark-4.0.0-bin-hadoop3.tgz
#!pip install -q findspark

# Definindo variáveis de ambiente
# import os
#os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-17-openjdk-amd64"
#os.environ["SPARK_HOME"] = "/content/spark-4.0.0-bin-hadoop3"

# Importação da biblioteca findspark
import findspark
findspark.init('spark-4.0.0-bin-hadoop3')

# Iniciando sessão local
from pyspark.sql import SparkSession
#sc = SparkSession.builder.master('local[*]').getOrCreate()
spark = SparkSession.builder.appName("sprint6").getOrCreate()

#!pip install boto3

import boto3

caminho_csv = 'movies.csv'

caminho_parquet = 'movies.parquet'

df = spark.read.csv(caminho_csv, header=True, inferSchema=True)

df.write.parquet(caminho_parquet)

df_json = spark.read.option("multiline", True).json("json/*.json")

caminho_parquet = 'tmdb.parquet'

df_json.write.mode("overwrite").parquet(caminho_parquet)

s3_client = boto3.client('s3',
   aws_access_key_id='chave',
   aws_secret_access_key='chave',
   aws_session_token='chave',
   region_name='us-east-1'
)

s3_client.upload_file('/content/movies.parquet/part-00000-9a2d14df-e636-42a0-95d6-0569d484ac95-c000.snappy.parquet', 'data-lake-hemily', 'Trusted/Local/Parquet/Movies/2025/09/11/movies.parquet')

s3_client.upload_file('/content/tmdb.parquet/part-00000-09a0da23-de02-4276-a0d3-e98abbe7c1b8-c000.snappy.parquet', 'data-lake-hemily', 'Trusted/TMDB/Parquet/Movies/2025/09/11/movies_1.parquet')

s3_client.upload_file('/content/tmdb.parquet/part-00001-09a0da23-de02-4276-a0d3-e98abbe7c1b8-c000.snappy.parquet', 'data-lake-hemily', 'Trusted/TMDB/Parquet/Movies/2025/09/11/movies_2.parquet')
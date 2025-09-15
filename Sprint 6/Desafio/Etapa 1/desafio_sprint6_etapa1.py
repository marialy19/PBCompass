#!pip install boto3
#!pip install pandas

import boto3
import pandas as pd

df_movies = pd.read_csv('movies.csv', sep='|')

df_filtro = df_movies[(df_movies['generoArtista'] == 'actress') & (df_movies['genero'] == 'Comedy')]

df_filtro = df_filtro[~df_filtro['id'].duplicated(keep=False)]

with open('movies_filter.csv', 'w') as f:
    df_filtro.to_csv(f, index=False)

s3_client = boto3.client('s3',
   aws_access_key_id='chave',
   aws_secret_access_key='chave',
   aws_session_token='chave',
   region_name='us-east-1'
)

s3_client.upload_file('movies_filter.csv', 'data-lake-hemily', 'Raw/Local/CSV/Movies/2025/09/11/movies.csv')
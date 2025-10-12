# Desafio Final

## Questionamentos da análise:

- Quais atrizes aparecem em mais filmes bem avaliados e/ou mais populares?

- Que relação o número de votos possui com as notas médias dos filmes?

1. Etapa 1 - Camada Raw

	Na etapa 1, foi feita a extração dos dados do CSV recebido para o desafio, assim como a extração de dados por meio da API TMDB para a camada Raw do Data Lake. 

	Na extração de dados a partir do TMDB, somente foram extraídos dados de filmes de comédia e animação, os quais foram os gêneros designados para a Squad 1 do PB.

	Os dados provindos do CSV foram armazenados em arquivos de formato CSV no Bucket S3 'data-lake-hemily', enquanto os dados provindos da API TMDB foram armazenados em arquivos JSON a fim de serem armazenados no Bucket S3. 


2. Etapa 2 - Camada Trusted

	A partir dos arquivos na camada Raw do Data Lake, fez-se a limpeza dos dados a fim de que estes contenham somente os dados que seriam necessários para a futura análise: dados estes sobre filmes estrelados por atrizes femininas.

	Após a limpeza dos dados, criu-se arquivos Parquet a fim de enviá-los ao Bucket S3 e armazená-los na camada Trusted do Data Lake.

3. Etapa 3 -  Camada Refined

	Na etapa 3 do desafio final, foram extraídos os dados da camada Trusted a fim de realizar novamente uma limpeza de dados para enviá-los a camada Refined do Data Lake.

	Foram retiradas do conjunto de dados colunas julgadas desnecessárias para a futura análise. Os dados foram, então, enviados em arquivos Parquet para o Bucket S3.

	 A seguir, por meio de um Crawler, foi feito o upload do Schema das tabelas do conjunto de dados ao AWS Glue, para que estas pudessem ser utilizadas pelo QuickSight de forma mais fácil.

4. Etapa 4 - Análise Final

	Para a parte final do desafio, foi feito um Dashboard com as análises feitas por meio do QuickSight.

	Foi criada uma fonte de dados chamada 'data-lake-filmes-atores', a partir da qual se criou o conjunto de dados 'actors', o qual será utilizado para a análise. Para a criação da fonte de dados, foi-se utilizado o serviço AWS Athena.

	Segue as imagens de evidência:
	![Imagem de Execução](../Evidências/Evidencia%20(5).png)
	![Imagem de Execução](../Evidências/Evidencia%20(6).png)

	A seguir, iniciou-se o desenvolvimento da análise com base no conjunto de dados 'actors', no qual foi realizada a limpeza de dados nas etapas anteriores do desafio final, a fim de que se tenha somente os dados necessários para a análise.

	O primeiro gráfico criado foi um mapa de árvore, a fim de se entender quais atrizes aparecem em mais filmes com maiores notas médias. 

	Percebeu-se, a partir do mapa, que os filmes com atrizes femininas contidos no conjunto de dados contém notas médias variando de no mínimo 4.6 a 7.3. A atriz com maior participação em filmes de comédia é Ossi Oswalda, porém a média das notas médias de seus filmes não está entre as maiores. Atrizes como Helen Freeman e Mary Pickford possuem notas médias maiores, em contrapartida a atrizes como Ressel Orla e Fay Tincher, que possuem notas médias mais próximas do mínimo.

	Imagem de Evidência:

	![Imagem de Execução](../Evidências/Evidencia%20(1).png)

	A partir dessa análise, em seguida foi realizada a pergunta: qual a correlação das notas médias dos filmes com seus números de votos?

	A fim de entender a correlação dos dois tipos de dados, foi a priori feita uma tabela a fim de se enxergar com mais clareza os números de votos de cada filme de cada atriz. Os dados de número de votos da tabela foram organizados de forma decrescente. 

	A partir disso, percebeu-se que os filmes Die Austernprinzessin com a atriz Ossi O. e The Hoodlum com a atriz Mary P. possuem uma grande diferença de votos em relação a outros filmes. Porém, enquanto o filme de Mary P. está entre os com maiores notas médias, os filmes de Ossi O. possuem um média mais baixa. Uma provável causa para isso seria o maior número de filmes se comparado as outras atrizes, porém o peso maior da média estaria com seu filme de maior sucesso, por conta, novamente, da grande discrepância entre os números de votos comparando seus filmes.

	Imagem de Evidência:

	![Imagem de Execução](../Evidências/Evidencia%20(2).png)

	Para uma melhor visualização dos dados da tabela, foi criado um gráfico de pizza com as somas dos números de votos nos filmes de comédia das atrizes.

	A partir deste gráfico, pôde-se visualizar que, entre as atrizes com filmes com maiores números de votos, uma minoria possui notas médias próximas ao mínimo (Gull C., Louise F. e Irene V., Martha K., Elsie E.), enquanto as outras atrizes possuem notas mais próximas ao máximo.

	Imagem de Evidência:

	![Imagem de Execução](../Evidências/Evidencia%20(4).png)

	Para então finalizar a análise, criou-se um gráfico de linhas o qual mostra a correlação entre o número de votos e as notas médias. A partir deste gráfico, percebe-se que as maiores concentrações de números de votos se encontram em notas médias maiores que a mediana doas notas. Pode-se entender, então, que o número de votos dos filmes de comédia estrelados por atrizes femininas possui uma relação positiva com as notas médias dos mesmos.

	Imagem de Evidência:

	![Imagem de Execução](../Evidências/Evidencia%20(3).png)
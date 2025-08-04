# Etapas do Desafio da Sprint 3


1. [Etapa 1: Limpeza de dados](./Etapa1/)

    
    A fim de realizar a limpeza dos dados recebidos no arquivo csv 'concert_tours_by_women', utilizei a biblioteca Pandas. Explicarei as etapas tomadas a seguir, juntamente com o código utilizado.


    **1.1.** Deleção de colunas desnecessárias:


    ```
    tours = tours.drop(columns=['Peak', 'All Time Peak', 'Ref.'])
    ```


    **1.2.** Retirando caracteres especiais e convertendo dados de certas colunas para float:


    ```
    # Coluna Actual Gross
    tours['Actual gross'] = tours['Actual gross'].str.replace('$', '')
    tours['Actual gross'] = tours['Actual gross'].str.replace(',', '')
    tours['Actual gross'] = tours['Actual gross'].str.replace('[b]', '')
    tours['Actual gross'] = tours['Actual gross'].str.replace('[e]', '')
    tours['Actual gross'] = tours['Actual gross'].astype(float)

    # Coluna Adjusted Gross
    tours['Adjustedgross (in 2022 dollars)'] = tours['Adjustedgross (in 2022 dollars)'].str.replace('$', '')
    tours['Adjustedgross (in 2022 dollars)'] = tours['Adjustedgross (in 2022 dollars)'].str.replace(',', '')
    tours['Adjustedgross (in 2022 dollars)'] = tours['Adjustedgross (in 2022 dollars)'].astype(float)

    # Coluna Average Gross
    tours['Average gross'] = tours['Average gross'].str.replace('$', '')
    tours['Average gross'] = tours['Average gross'].str.replace(',', '')
    tours['Average gross'] = tours['Average gross'].astype(float)

    # Coluna Tour title
    tours['Tour title'] = tours['Tour title'].str.replace(' ‡[4][a]', '')
    tours['Tour title'] = tours['Tour title'].str.replace(' †', '')
    tours['Tour title'] = tours['Tour title'].str.replace(' ‡[21][a]', '')
    tours['Tour title'] = tours['Tour title'].str.replace(' *', '')
    ```


    **1.3.** Deletando a coluna Year(s) e copiando seus dados para novas colunas:


    ```
    tours = tours.drop(columns=['Year(s)'])
    tours.insert(7, 'Start year', [2023, 2023, 2008, 2018, 2018, 2012, 2008, 2023, 2016, 2015, 2013, 2009, 2014, 2002, 2006, 2013, 2012, 2015, 2016, 2013])
    tours.insert(8, 'End year', [2024, 2023, 2009, 2019, 2018, 2012, 2009, 2024, 2016, 2015, 2014, 2011, 2015, 2005, 2006, 2014, 2013, 2016, 2017, 2014])
    ```


    **1.4.** Finalmente, gerei o arquivo csv com os dados tratados:


    ```
    tours.to_csv('csv_limpo.csv', index=False)
    ```

    - Obtive, então, o arquivo csv a seguir:


    ![Evidência 1](../Evidências/Evidencia%20(4).png)

    **IMPORTANTE:**
    
    - Porém, ao tentar realizar a build da imagem do código 'etl.py', ocorreu repetidamente o erro de conexão ao tentar utilizar o PIP do Python para baixar a biblioteca Pandas:


    ![Evidência 2](../Evidências/EvidenciaErro%20(1).png)


    - O erro indica ruim conexão com a internet. A fim de remediar isso, utilizei '--default-timeout=200' para aumentar o timeout do PIP e dar mais tempo para a conexão ocorrer. Entretanto, houve o mesmo erro:


    ![Evidência 3](../Evidências/EvidenciaErro%20(2).png)


    - Em uma de minhas tentativas de checar o erro, fiz o update do 'apt-get', porém, com se pode ver nas evidências a seguir, foi possível estabelecer conexão (*Failed to Fetch [...] Connection Time out*), porém não foi possível realizar o download dos pacotes a tempo do Timeout. Nota-se, assim, o problema de conexão novamente:  


    ![Evidência 4](../Evidências/EvidenciaErro%20(4).png)



    ![Evidência 5](../Evidências/EvidenciaErro%20(3).png)


    - Em outra tentativa de contruir a imagem, instalei o docker em ambiente Ubuntu (WSL). Entretanto, houve o mesmo erro de conexão:


    ![Evidência 6](../Evidências/EvidenciaErro%20(5).png)


    - Dessa forma, após repetidas tentativas diferentes de checar se o problema era realmente a conexão (podendo ser também Firewall e Proxy), a fim de realizar a entrega a tempo, utilizou-se outro computador para realizar a construção das imagens.


    **1.5.** Construção da imagem de tratamento de dados:


    A priori, utilizou-se o código a seguir no dockerfile:


    ```
    FROM python:3.12

    RUN pip install --default-timeout=1000 pandas

    WORKDIR /etl

    COPY . .

    CMD ["python", "./etl.py"]
    ```



    - Evidência de construção da imagem:



     ![Evidência 7](../Evidências/Evidencias%20(1).jpg)



     - Evidência da utilização do código 'etl.py':



     ![Evidência 8](../Evidências/Evidencias%20(5).jpg)



     ![Evidência 9](../Evidências/Evidencias%20(4).jpg)



     ![Evidência 10](../Evidências/Evidencias%20(3).jpg)



     - Afinal, segue o arquivo com os dados tratados a seguir: [csv_limpo.csv](../Desafio/Etapa1/csv_limpo.csv)
    
2. [Etapa 2: Processamento de Dados](../Desafio/Etapa2/)


    Para a realização desta etapa, utilizou-se as bibliotecas Pandas e Matplotlib.


    **2.1** Construção da imagem de processamento de dados:


    Para construir a imagem, utilizou-se o código a seguir no dockerfile:


    ```
    FROM python:3.12

    RUN pip install pandas

    RUN pip install matplotlib

    WORKDIR /job

    COPY . .

    CMD ["python", "./job.py"]
    ```

    - Evidência de construção da imagem:


    ![Evidência 11](../Evidências/Evidencias%20(10).jpg)

    - Respostas das Q1, Q2 e Q3, armazenadas em arquivo txt:


    ![Evidência 12](../Evidências/Evidencias%20(7).jpg)


    - Código utilizado para extração dos dados:


    ```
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
    ```

    - Código utilizado para geração do arquivo com as repostas: 


    ```
    with open('respostas.txt', 'w') as respostas:
        print(f"Q1: \n\n--- {artista_media_fat} \n\n Q2: \n\n --- {maior_media_gross} \n\n Q3: \n\n --- {shows_mais_lucrativos}", file=respostas)
    ```


    - [Arquivo txt com as respostas](./Etapa2/respostas.txt)


    - Gráfico gerado para a Q4:


    ![Evidência 13](../Evidências/Evidencias%20(6).jpg)


    - Código utilizado para extração dos dados:

    ```
    # Q4
    # Extraindo a soma de faturamento bruto por artista em uma tabela
    soma_gross = tours.groupby('Artist')['Actual gross'].sum()

    # Descobrindo que é a artista com maior número de aparições e total de faturamento bruto
    artista_soma_fat = pd.merge(freq_artist, soma_gross, on='Artist', how='inner').head(1)

    # Extraindo dados da artista
    artista_anos = tours[(tours['Artist'] == 'Taylor Swift')]
    artista_anos = artista_anos[['Actual gross', 'Start year']]
    ```

    - Código utilizado para geração do gráfico:


    ```
    artista_anos.plot.line(x='Start year', y='Actual gross')
    plot.show()
    ```


    - [Imagem do gráfico](./Etapa2/GraficoQ4.png)


    - Gráfico gerado para a Q5:


    ![Evidência 14](../Evidências/Evidencias%20(2).jpg)


    - Código utilizado para extração dos dados:


    ```
    # Q5
    # Extraindo colunas necessarias
    artistas_mais_shows = tours[['Artist', 'Shows']]

    # Calculando soma dos shows por artista
    artistas_mais_shows = artistas_mais_shows.groupby('Artist')['Shows'].sum()

    # Extraindo quais as 5 artistas com mais shows
    artistas_mais_shows = artistas_mais_shows.sort_values(ascending=False).head(5)
    ```

    - Código utilizado para geração do gráfico:
    

    ```
    artistas_mais_shows.plot.bar(x='Artist', y='Shows')
    plot.show()
    ```


    - [Imagem do gráfico](./Etapa2/GraficoQ5.png)


3. [Etapa 3: Compose](../Desafio/Volume/)

    - Código feito para a realização da etapa 3:


    ```
    services:
    teste1: # container
        build:
            context: ../Etapa1

    teste2: # container
        build:
            context: ../Etapa2
    ```
    
    - Evidências:
    
    ![Evidência 15](../Evidências/Evidencias%20(8).jpg)

    ![Evidência 16](../Evidências/Evidencias%20(9).jpg)
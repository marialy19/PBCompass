# Instruções

Neste arquivo você apresentará suas entregas referentes ao desafio. Utilize o diretório "Desafio" para organizar seus artefatos e este README.md para fazer referência aos arquivos de código-fonte e demais entregáveis solicitados.

Esperamos que haja, minimamente:

- Passo a passo para obter o resultado entregue do desafio.
- Trechos de códigos e suas explicações.
- Relacionamento com a pasta de evidências (imagens).


# Etapas do Desafio da Sprint 2


1. [Etapa 1: Removendo linhas duplicadas](./Etapa%201/Desafio_Sprint2.ipynb)

    
    Para a primeira parte do desafio, na qual deveria remover linhas duplicadas do dataset, utilizei este código:
    ```
    sem_duplicatas = ps.drop_duplicates()
    sem_duplicatas
    ```
    - Obtive, por meio deste, o retorno a seguir:
    ![Evidência 1](../Evidencias/Evidencias%20(1).png)

2. [Etapa 2: Criando gráfico de barras com os top 5 Apps por número de instalações](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)

    
    Na segunda parte do desafio, a fim de extrair os Top 5 Apps por número de instalações, utilizei o código:
    ```
    sem_duplicatas.sort_values(by='Installs', ascending=False).head(5)
    ```
    Porém, ao rodar o código, percebi um erro na primeira linha, a qual continha o nome e a categoria do App agrupados na coluna App. Assim, fiz o código aseguir para corrigir este erro:
    ```
    sem_duplicatas.loc[10472, ['App', 'Category', 'Rating', 'Reviews', 'Size', 'Installs', 'Type', 'Price', 'Content Rating', 'Genres', 'Last Updated', 'Current Ver', 'Android Ver']] = ['Life Made', 'WI-Fi Touchscreen Photo Frame', 1.9, 19, '3.0M', '1,000+', 'Free', 0, 'Everyone', 'NaN', 'February 11, 2018', '1.0.19', '4.0 and up']
    ```
    Novamente, fiz a obsevação da extração por meio do código a seguir, e percebi que o erro havia sido consertado:
    ```
    top5instalacoes = sem_duplicatas[['App', 'Installs']].sort_values(by='Installs', ascending=False).head(5)
    top5instalacoes
    ```
    Depois disto, para utilização dos dados na criação do gráfico, fiz a conversão do tipo de dados da coluna para Float:
    ```
    top5instalacoes.insert(2, 'InstallsNum', [500000000, 500000000, 500000000, 500000000, 500000000])

    top5instalacoes['InstallsNum'].astype(float)
    ```

    Utilizei, então, o código seguinte para criação do gráfico:
    ```
    top5instalacoes.plot.bar(x='App', y='InstallsNum')
    ```
    
    
    - Recebi em retorno o gráfico:
    ![Evidência 2](../Evidencias/Evidencias%20(2).png)

3. [Etapa 3: Criando gráfico de Pizza mostrando as categorias de Apps existentes no dataset de acordo com a frequência em que elas aparecem](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)
    
    
    A princício, criei uma tabela para armazenar os dados da coluna Categoria.
    ```
    apps_categorias = sem_duplicatas[['Category']]
    ```
    Extraí a frequência das categorias:
    ```
    freq_categorias = apps_categorias.Category.value_counts()
    ```
    Criei tabelas para armazenar as frequências maiores e menores que 200.
    ```
    freq_grandes = freq_categorias[(freq_categorias > 200)]
    freq_pequenas = freq_categorias[(freq_categorias <= 200)]
    ```
    
    
    - Fiz a criação do gráfico geral:
    ```
    freq_categorias.plot.pie(ylabel='')
    ```
    
    
    - Retorno:
    ![Evidência 3](../Evidencias/Evidencias%20(3).png)
    

    - Criação do gráfico de frequências maiores:
    ```
    freq_categorias.plot.pie(ylabel='')
    ```
    
    
    - Retorno:
    ![Evidência 4](../Evidencias/Evidencias%20(4).png)
    
    
    - Criação do gráfico de frequências menores:
    ```
    freq_categorias.plot.pie(ylabel='')
    ```
    
    
    - Retorno:
    ![Evidência 5](../Evidencias/Evidencias%20(5).png)
4. [Etapa 4: App mais caro existente no dataset](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)
    
    
    Na etapa 4, criei uma tabela com os dados das colunas App e Price, e fiz a conversão dos dados para float:
    ```
    apps_price = sem_duplicatas[['App', 'Price']]

    apps_price['Price'] = apps_price['Price'].str.replace('$', '')

    apps_price['Price'] = apps_price['Price'].astype(float)
    ```
    Extraí, então, o nome e o preço do App mais caro:
    ```
    app_mais_caro = apps_price[['App', 'Price']].sort_values(by='Price', ascending=False)

    app_mais_caro.head(1)
    ```
    - Recebi o retorno:
    ![Evidência 6](../Evidencias/Evidencias%20(6).png)
5. [Etapa 5: Quantidade de Apps classificados como 'Mature +17'](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)
    
    
    Para descobrir a quantidade de Apps classificados como 'Mature 17+', fiz a criação de uma tabela para armazenar os dados necessários:
    ```
    mature_17 = sem_duplicatas[(sem_duplicatas['Content Rating'] == 'Mature 17+') | (sem_duplicatas['Content Rating'] == 'Mature +17')]
    ```
    Para mostrar a quantidade de apps classificados como Mature 17+, utilizei o código:
    ```
    mature_quant = mature_17['Content Rating'].value_counts()
    print(f"A quantidade de jogos classificados como Mature +17 é: {int(mature_quant.iloc[0])}.")
    ```
    - Retorno:
    ![Evidência 7](../Evidencias/Evidencias%20(7).png)
6. [Etapa 6: Top 10 Apps por numero de reviews, em ordem decrescente pelo número de reviews](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)

    A fim de extrair os Top 10 Apps por numero de reviews, fiz, primeiramente, a criação de uma tabela para armazenar as colunas App e Reviews:
    ```
    apps_reviews = sem_duplicatas[['App', 'Reviews']]
    ```
    Então, converti os valores da coluna Review em inteiros:
    ```
    apps_reviews['Reviews'] = apps_reviews['Reviews'].astype(int)
    ```
    Após isso, utilizei esse código para extrair os Top 10 Apps com mais reviews:
    ```
    app_mais_reviews = apps_reviews[['App', 'Reviews']].sort_values(by='Reviews', ascending=False)
    app_mais_reviews.head(10)
    ```
    - Retorno:
    ![Evidência 8](../Evidencias/Evidencias%20(8).png)
7. [Etapa 7.1: 10 Apps com menos reviews](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)


    A fim de extrair os 10 apps com menos número de reviews, utilizei o código:
    ```
    app_menos_reviews = apps_reviews[['App', 'Reviews']].sort_values(by='Reviews', ascending=True)
    app_menos_reviews.head(10)
    ```
    - Retorno:
    ![Evidência 9](../Evidencias/Evidencias%20(9).png)
8. [Etapa 7.2: Quantidade de Apps grátis](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)


    A fim de extrair os apps grátis, criei, a priori, uma tabela com a coluna Type em que o valor contido seja 'Free':
    ```
    apps_free = sem_duplicatas[sem_duplicatas['Type'] == 'Free']
    ```
    Utilizei, então, o código a seguir para extrair a quantidade de apps classificados como Free (grátis).
    ```
    apps_free_quant = apps_free['Type'].value_counts()
    print(f"A quantidade de jogos do tipo Free é: {int(apps_free_quant.iloc[0])}.")
    ```
    - Retorno:
    ![Evidência 10](../Evidencias/Evidencias%20(10).png)
9. [Etapa 8.1: Criando gráfico da quantidade de Apps com 1 a 10 Reviews](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)

    A fim de criar um gráfico com os a quantidade de apps com 1 a 10 reviews, utilizei o código:

    ```
    freq_apps_reviews = app_menos_reviews.Reviews.value_counts()
    freq_apps_reviews = freq_apps_reviews.sort_values(ascending=False)
    freq_apps_reviews = freq_apps_reviews[(freq_apps_reviews.index > 0) & (freq_apps_reviews.index <= 10)]
    freq_apps_reviews.plot.pie(ylabel='Frequencia de Apps com 1 a 10 Reviews.')
    ```
    - Retorno:
    ![Evidência 11](../Evidencias/Evidencias%20(11).png)
10. [Etapa 8.2: Criando gráfico de comparação de tipos de App (Free ou Paid)](../Desafio/Etapa%201/Desafio_Sprint2.ipynb)


    A fim de comparar a quantidade de apps pagos e grátis, utilizei o código a seguir para criação de gráfico:
    ```
    apps_tipo = sem_duplicatas['Type'].value_counts()
    apps_tipo.plot.bar(xlabel='Tipo')
    ```
    - Retorno:
    ![Evidência 12](../Evidencias/Evidencias%20(12).png)
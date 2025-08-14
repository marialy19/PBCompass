# Etapas do Desafio da Sprint 4


1. [Etapa 1: Limpeza de dados, criação de Bucket e upload ao Bucket](./Desafio/etapa1.ipynb)

    
    A priori, foi feita a importação das bibliotecas boto3 e pandas, assim como foi criado um DataFrame inicial com os dados do arquivo CSV 'Ações de extensão - Ações de extensão.csv'.


    **1.1.** Renomeação de colunas com o mesmo nome:

    Após análise do DataFrame, percebeu-se necessidade de renomear as colunas CÓDIGO e CÓDIGO.1, a fim de esclarecer melhor as colunas.


    ```
    df.rename(columns={'CÓDIGO': 'STATUS'}, inplace=True)

    df.rename(columns={'CÓDIGO.1': 'CÓDIGO'}, inplace=True)
    ```

    - Segue a execução do código:

    ![Evidência 1](../Evidencias/Evidencia%20(2).png)

    **1.2.** Verificação de duplicatas e criação de arquivo CSV:

    A seguir, fez-se uma análise para procurar duplicatas no DataFrame. Não foram encontradas nenhuma linhas duplicadas.

    ```
    duplicatas = df.duplicated()

    df[duplicatas]
    ```

    Após isso, criou-se um arquivo CSV com o Dataframe atualizado.

    ```
    df.to_csv('Ações de extensão - Tratado.csv')
    ```

    - Segue a execução do código:

    ![Evidência 2](../Evidencias/Evidencia%20(4).png)

    **1.3.** : Escolha dos questionamentos realizados na etapa 2:

    Na etapa 2 do desafio, serão analisadas as seguintes questões sobre os dados:

    - Função de String:
        - Quais Ações de Extensão são de Prestação de Serviços? (Análise baseada na coluna de CÓDIGO)

    - Cláusula que filtra dados usando ao menos dois operadores lógicos:
        - Quais projetos do Campus de Belém estão em andamento?
    
    - Função de agregação:
        - Qual o coordenador com mais projetos?

    **1.4.** Exportação dos dados para Bucket S3:

    Foi criada uma interface com o S3 a partir do código e então foi criado um Bucket, como demonstrado nas imagens a seguir.

    - Criação de interface com o S3:


    ![Evidência 3](../Evidencias/Evidencia%20(5).png)


    - Criação do Bucket:


    ![Evidência 4](../Evidencias/Evidencia%20(6).png)

    **1.5.** Upload do CSV no Bucket:

    Foi utilizado o código:

    ```
    s3_client.upload_file('Ações de extensão - Tratado.csv', 'meu-desafio-csv', 'Ações de extensão - Tratado.csv')
    ```

    - Imagem de execução:

    ![Evidência 5](../Evidencias/Evidencia%20(7).png)

2. [Etapa 2: Análises do DataFrame](./Desafio/etapa2.ipynb)

    Para iniciar a etapa 2 do desafio, foi feita a importação das bibliotecas boto3, pandas e smart open, assim como foi novamente criada uma conexão com o S3.

    ![Evidência 6](../Evidencias/Evidencia%20(14).png)

    **2.1** Leitura do arquivo do Bucket e criação de DataFrame:

    ```
    nome_bucket = "meu-desafio-csv"
    nome_csv = "Ações de extensão - Tratado.csv"
    obj = s3_client.get_object(Bucket= nome_bucket, Key= nome_csv)
    s3_df = pd.read_csv(obj['Body'])
    ```

    - Imagem de Execução:

    ![Evidência 7](../Evidencias/Evidencia%20(15).png)

    **2.2** Retirada de caractere indesejado:

    Após análise do arquivo, percebe-se que foi adicionado '\n' em algumas linhas da coluna NOME DO CAMPUS. Utilizou-se do seguinte código para realizar a retirada do caracter:

    ```
    s3_df['NOME DO CAMPUS'] = s3_df['NOME DO CAMPUS'].str.replace('\n', '')
    ```

    - Imagem de Execução:

    ![Evidência 8](../Evidencias/Evidencia%20(16).png)


    **2.3** Função de String:

    Utilizou-se da função startswith para se analisar quais Ações de Extensão são de Prestação de Serviços, sendo esta análise baseada na coluna CÓDIGO.

    ```
    # Criação de novo DF
    prestacao_servicos = s3_df
    # Função startswith: valores que iniciam com 'PS' retornam True. Retornos são armazenados na nova coluna.
    prestacao_servicos['PRESTAÇÃO DE SERVIÇOS'] = s3_df.CÓDIGO.str.startswith('PS')
    # Caso o valor seja True, a linha permanece na tabela
    prestacao_servicos = prestacao_servicos[prestacao_servicos['PRESTAÇÃO DE SERVIÇOS'] == True]
    prestacao_servicos
    ```


    - Imagem de Execução:

    ![Evidência 9](../Evidencias/Evidencia%20(18).png)
    

    **2.4** Cláusula que filtra dados usando ao menos dois operadores lógicos: Quais Ações do Campus de Tomé-Açu estão em andamento?


    Para fazer a análise, foi utilizado o código a seguir:


    ```
    tomeacu_em_execucao = s3_df[(s3_df['NOME DO CAMPUS'] == 'CAMPUS DE TOMÉ-AÇU') & (s3_df['STATUS'] == 'EM EXECUÇÃO')]
    tomeacu_em_execucao
    ```

    
    - Imagem de Execução:

    ![Evidência 10](../Evidencias/Evidencia%20(19).png)


    **2.5** Função de agregação:

    A fim de descobrir qual o coordenador com mais projetos, utilizou-se a função count. Segue o código:


    ```
    coordenador_mais_projetos = s3_df.groupby('COORDENADOR')['COORDENADOR'].count().sort_values(ascending=False).head(1)
    coordenador_mais_projetos  
    ```
    
    
    - Imagem de Execução:

    ![Evidência 11](../Evidencias/Evidencia%20(20).png)


    **2.6** Criação de arquivos CSV com os DFs resultantes:


    Foi utilizado o código a seguir para criar os arquivos CSV:


    ```
    prestacao_servicos.to_csv('funcao_string.csv')
    tomeacu_em_execucao.to_csv('operadores_logicos.csv')
    coordenador_mais_projetos.to_csv('funcao_agregacao.csv')
    ```

    Para finalizar a etapa 2 do desafio, fez-se o upload dos arquivos no Bucket com o código:


    ```
    s3_client.upload_file('funcao_string.csv', 'meu-desafio-csv', 'funcao_string.csv')
    s3_client.upload_file('operadores_logicos.csv', 'meu-desafio-csv', 'operadores_logicos.csv')
    s3_client.upload_file('funcao_agregacao.csv', 'meu-desafio-csv', 'funcao_agregacao.csv')
    ```
    
    
    - Imagem de Execução:

    ![Evidência 12](../Evidencias/Evidencia%20(21).png)
    

    - Imagem dos arquivos armazenados no Bucket:

    ![Evidência 13](../Evidencias/Evidencia%20(17).png)
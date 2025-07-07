# Resumo da Sprint

**SQL:** Durante a Sprint, foram exercitados comandos básicos (como SELECT, ORDER BY, WHERE etc), funções agregadas (COUNT, AVG, GROUP BY, HAVING etc), join, unions e subqueries. Estes conteúdos aprendidos foram utilizados durante a Sprint para extrair diversos dados específicos do banco de dados e para criação e alteração de tabelas.

**Modelagem Relacional e Dimensional:** Durante o desafio da Sprint, a criação e o entedimento do relacionamento entre tabelas em um banco de dados foi essencial a fim de realizar a normalização do mesmo. Além disso, aprendi sobre Views, e sobre tabelas Dimensão e Fato.

# Exercícios


1. :
[Respostas dos Exercícios do Caso de Estudo Biblioteca](./Exercicios/Linguagem%20SQL%20-%20Exercícios%20-%20Caso%20de%20Estudo%20Biblioteca/Linguagem_SQL-Exercicios-Caso_de_estudo_Biblioteca.sql)


2. :
[Respostas dos Exercícios do Caso de Estudo Loja](./Exercicios/Linguagem%20SQL%20-%20Exercícios%20-%20Caso%20de%20Estudo%20Loja/Linguagem_SQL-Exercicios-Caso_de_Estudo_Loja.sql)

3. : [Queries dos Exercícios II de Linguagem SQL](./Exercicios/Linguagem%20SQL%20-%20%20Exercícios%20II/Exercício_SQL_II_Queries.sql)

4. : [Resposta da Etapa 1 dos Exercícios II de Linguagem SQL](./Exercicios/Linguagem%20SQL%20-%20%20Exercícios%20II/Exercício_SQL_II_Etapa%201.csv)

5. : [Resposta da Etapa 1 dos Exercícios II de Linguagem SQL](./Exercicios/Linguagem%20SQL%20-%20%20Exercícios%20II/Exercício_SQL_II_Etapa%202.csv)



# Evidências do Desafio da Sprint

## Etapa 1


Durante a primeira etapa do desafio, após analisar a tabela 'tb_locacao', decidi por dividir certos dados armazenados nela entre as tabelas 'tb_cliente', 'tb_vendedor', 'tb_carro' e 'tb_combustivel'.

Nas evidências a seguir serão mostradas as etapas de criação, inserção de dados, confirmação da inserção correta dos dados e deletamento das tabelas duplicadas desnecessárias na tabela 'tb_locacao'.


- Evidência da criação da tabela 'tb_combustivel':


![Evidencia 1](./Evidencias/Etapa1/EvidenciasS1E1%20(17).png)


- Evidência de inserção de dados na tabela 'tb_combustivel':


![Evidencia 2](./Evidencias/Etapa1/EvidenciasS1E1%20(18).png)


- Confirmação da inserção de dados correta na tabela 'tb_combustivel':


![Evidencia 3](./Evidencias/Etapa1/EvidenciasS1E1%20(21).png)


- Evidência do deletamento das tabelas duplicadas desnecessárias na tabela 'tb_locacao':


![Evidencia 4](./Evidencias/Etapa1/EvidenciasS1E1%20(22).png)

`IMPORTANTE: Os próximos passos de normalização do banco de dados seguiram este processo de criação de tabelas, inserção de dados, confirmação da inserção dos dados e deleção de colunas. Para mais evidências da etapa, acesse:` [Evidências da Etapa1](./Evidencias/Etapa1)


- Segue o diagrama do banco de dados após o processo de normalização:


![Evidencia 5](./Evidencias/Etapa1/Diagrama_S1E1.png)


[Acesse aqui o código completo da Etapa 1.](./Desafio/etapa-1/Script_Etapa1.sql)


## Etapa 2


Durante a etapa 2 do desafio, foram utilizadas Views para a modelagem dimensional das tabelas. Segue fotos evidenciando o processo de criação de Views das tabelas Dimensão 'dim_cliente', 'dim_carro', 'dim_vendedor', 'dim_tempoLocacao' e 'dim_tempoEntrega', assim como a criação da View da tabela Fato 'fato_locacao'.


- Criação da View 'dim_carro':


![Evidencia 6](./Evidencias/Etapa2/EvidenciasS1E2%20(6).png)


- Criação da View 'fato_locacao':


![Evidencia 7](./Evidencias/Etapa2/EvidenciasS1E2%20(7).png)


`IMPORTANTE: Os próximos passos da etapa 2 seguiram este processo de criação de Views. Para mais evidências da etapa, acesse:` [Evidências da Etapa2](./Evidencias/Etapa2)


- Segue o diagrama do banco após o processo:


![Evidencia 8](./Evidencias/Etapa2/Diagrama_completo_concessionaria_desafio.png)


[Acesse aqui o código completo da Etapa 2.](./Desafio/etapa-2/Script_Etapa2.sql)


# Certificados


[Certificado do Curso Data & Analytics - PB - AWS - 1/10](./Certificados/Certificado_DataAnalytics_1_10_AWS.pdf)



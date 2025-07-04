-- Criação da VIEW dim_tempoEntrega
create view dim_tempoEntrega as
	select distinct
		dataEntrega as dataEntrega,
		strftime('%Y', dataEntrega) as ano,
		strftime('%m', dataEntrega) as mes,
		strftime('%d', dataEntrega) as dia,
		horaEntrega as hora
	from tb_locacao 
	
-- Criação da VIEW dim_tempoLocacao
create view dim_tempoLocacao as
	select distinct
		dataLocacao as dataLocacao,
		strftime('%Y', dataLocacao) as ano,
		strftime('%m', dataLocacao) as mes,
		strftime('%d', dataLocacao) as dia,
		horaLocacao as hora
	from tb_locacao 
	
-- Criação da VIEW dim_vendedor
create view dim_vendedor as
	select distinct
		idVendedor as id,
		nomeVendedor as nome,
		sexoVendedor as sexo,
		estadoVendedor as estado
	from tb_vendedor 
	
-- Criação da VIEW dim_cliente
create view dim_cliente as
	select distinct
		idCliente as id,
		nomeCliente as nome,
		cidadeCliente as cidade,
		estadoCliente as estado,
		paisCliente as pais
	from tb_cliente

/*
-- Ao analisar novamente as dimensões de tempo, percebe-se que estão todas com dados NULL em ano, mes e dia.
-- O problema apresentado se deu por conta dos dados desformatados de data na tabela tb_locacao.

-- Update da tb_locacao para formatar as datas no formato YYYY-MM-DD
update tb_locacao
set dataLocacao = 
	substr(replace(dataLocacao, '.', ''), 1, 4) || '-' ||
	substr(dataLocacao, 5, 2) || '-' ||
	substr(dataLocacao, 7, 2)
  
update tb_locacao
set dataEntrega = 
	substr(replace(dataEntrega, '.', ''), 1, 4) || '-' ||
	substr(dataEntrega, 5, 2) || '-' ||
	substr(dataEntrega, 7, 2)
*/

-- Criação da VIEW dim_carro
create view dim_carro as
	select 
		idCarro as id,
		ca.kmCarro as km,
		ca.chassiCarro as chassi,
		ca.marcaCarro as marca,
		ca.modeloCarro as modelo,
		ca.anoCarro as ano,
		co.tipoCombustivel as combustivel
		from tb_carro as ca
		join tb_combustivel as co on ca.idCombustivel = co.idCombustivel
		
-- Criação da fato_locacao
create view fato_locacao as
	select 
		idLocacao,
		idCliente,
		idCarro,
		idVendedor,
		dataLocacao,
		dataEntrega,
		qtdDiaria as quantidadeDiaria,
		vlrDiaria as valorDiaria
	from tb_locacao
	
-- Analisando as tabelas resultantes 
select * from dim_cliente

select * from tb_cliente 

select * from dim_carro dc 

select * from dim_tempoEntrega dte 

select * from dim_tempoLocacao dtl 

select * from dim_vendedor dv 

select * from fato_locacao 
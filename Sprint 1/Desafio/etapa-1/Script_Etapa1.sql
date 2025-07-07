-- TB_CLIENTE

-- Criando nova tabela com as colunas relacionadas a cliente da tb_locacao.
create table tb_cliente (
	idCliente int not null, 
	nomeCliente varchar, 
	cidadeCliente varchar, 
	estadoCliente varchar, 
	paisCliente varchar,
	primary key ('idCliente'),
	constraint 'fk_idCliente' foreign key ('idCliente') references tb_locacao('idCliente')
)

-- inserção dos dados da tabela tb_locacao na nova tabela tb_cliente
insert into tb_cliente (idCliente, nomeCliente, cidadeCliente, estadoCliente, paisCliente) 
	select idCliente, nomeCliente, cidadeCliente, estadoCliente, paisCliente 
	from tb_locacao
	group by idCliente 

-- Confirmação da inserção dos dados
select * from tb_locacao group by idCliente order by idCliente

select * from tb_cliente order by idCliente 

-- Deletamento das tabelas duplicadas desnecessárias na tb_locacao (exceto idCliente).
alter table tb_locacao drop column nomeCliente;

alter table tb_locacao drop column cidadeCliente;

alter table tb_locacao drop column estadoCliente;

alter table tb_locacao drop column paisCliente;

-- TB_CARRO

-- Criando nova tabela com as colunas relacionadas a carro da tb_locacao.
create table tb_carro (
	idCarro int not null, 
	kmCarro int, 
	chassiCarro varchar, 
	marcaCarro varchar, 
	modeloCarro varchar,
	anoCarro int,
	idCombustivel int,
	primary key ('idCarro'),
	constraint 'fk_idCarro' foreign key ('idCarro') references tb_locacao('idCarro')
)

-- inserção dos dados da tabela tb_locacao na nova tabela tb_carro
insert into tb_carro (idCarro, kmCarro, chassiCarro, marcaCarro, modeloCarro, anoCarro, idCombustivel) 
	select idCarro, kmCarro, chassiCarro, marcaCarro, modeloCarro, anoCarro, idCombustivel 
	from tb_locacao
	group by idCarro 
	
-- Confirmação da inserção dos dados
select * from tb_locacao group by idCarro order by idCarro

select * from tb_carro order by idCarro 

-- Deletamento das tabelas duplicadas desnecessárias na tb_locacao (exceto idCarro).

alter table tb_locacao drop column kmCarro

alter table tb_locacao drop column chassiCarro

alter table tb_locacao drop column marcaCarro

alter table tb_locacao drop column modeloCarro

alter table tb_locacao drop column anoCarro

-- TB_GASOLINA

-- Criando nova tabela com as colunas relacionadas a combustivel da tb_locacao.
create table tb_combustivel (
	idCombustivel int not null, 
	tipoCombustivel varchar,
	primary key ('idCombustivel'),
	constraint 'fk_idCombustivel' foreign key ('idCombustivel') references tb_carro('idCombustivel')
)

-- inserção dos dados da tabela tb_locacao na nova tabela tb_combustivel
insert into tb_combustivel (idCombustivel, tipoCombustivel) 
	select idCombustivel, tipoCombustivel 
	from tb_locacao
	group by idCombustivel 

-- Confirmação da inserção dos dados
select * from tb_combustivel order by idCombustivel

select * from tb_locacao group by idCombustivel order by idCombustivel

select * from tb_carro

-- Deletamento das tabelas duplicadas desnecessárias na tb_locacao.

alter table tb_locacao drop column idCombustivel

alter table tb_locacao drop column tipoCombustivel

-- TB_VENDEDOR

-- Criando nova tabela com as colunas relacionadas a vendedor da tb_locacao.
create table tb_vendedor (
	idVendedor int not null,
	nomeVendedor varchar,
	sexoVendedor smallint,
	estadoVendedor varchar,
	primary key ('idVendedor'),
	constraint 'fk_idVendedor' foreign key ('idVendedor') references tb_locacao('idVendedor')
)

-- inserção dos dados da tabela tb_locacao na nova tabela tb_vendedor
insert into tb_vendedor (idVendedor, nomeVendedor, sexoVendedor, estadoVendedor)
	select idVendedor, nomeVendedor, sexoVendedor, estadoVendedor
	from tb_locacao
	group by idVendedor
	
-- Confirmação da inserção dos dados
select * from tb_locacao group by idVendedor order by idVendedor

select * from tb_vendedor order by idVendedor

-- Deletamento das tabelas duplicadas desnecessárias na tb_locacao (exceto idVendedor).
alter table tb_locacao drop column nomeVendedor

alter table tb_locacao drop column sexoVendedor

alter table tb_locacao drop column estadoVendedor
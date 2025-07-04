-- Caso de estudo "Loja"

-- Exercício 8
select vr.cdvdd, vr.nmvdd
from tbvendedor as vr
left join tbvendas as vs
	on vr.cdvdd = vs.cdvdd
where vs.status = 'Concluído'
group by vr.cdvdd
order by count(vs.status) desc
limit 1 

-- Exercício 9
select cdpro, nmpro
from tbvendas 
where dtven between '2014-02-03' and '2018-02-02' AND status = 'Concluído'
group by cdpro 
order by count(cdpro) desc 
limit 1 

select dtven from tbvendas

-- Exercício 10 (com CTE) para fins de treinamento
with qtd_vlr_ttl as (
	select vs.cdvdd, sum(vs.qtd * vs.vrunt) as valor_total_vendas 
	from tbvendas as vs
	where vs.status = 'Concluído'
	group by vs.cdvdd
) 
select vdd.nmvdd as vendedor, qvt.valor_total_vendas, round(qvt.valor_total_vendas * vdd.perccomissao/100, 2) as comissao 
from qtd_vlr_ttl as qvt
left join tbvendedor as vdd
	on qvt.cdvdd = vdd.cdvdd 
order by comissao desc

-- Exercício 10 (sem CTE)
select 
	vdd.nmvdd as vendedor,
	sum(vs.qtd * vs.vrunt) as valor_total_vendas, 
	round(sum(vs.qtd * vs.vrunt) * vdd.perccomissao/100, 2) as comissao 
from tbvendas as vs
left join tbvendedor as vdd
	on vs.cdvdd = vdd.cdvdd
where vs.status = 'Concluído'
group by vs.cdvdd
order by comissao desc 

-- Exercício 11
-- Apresente a query para listar o código e nome cliente com maior gasto na loja. 
-- As colunas presentes no resultado devem ser cdcli, nmcli e gasto, 
-- esta última representando o somatório das vendas (concluídas) atribuídas ao cliente.

select v.cdcli, v.nmcli, sum(v.qtd * v.vrunt) as gasto
	from tbvendas as v
	where v.status = 'Concluído'
	group by v.cdcli
	order by sum(v.qtd * v.vrunt) desc 
	limit 1 

-- Exercício 12
-- Apresente a query para listar código, nome e data de nascimento dos dependentes do vendedor 
-- com menor valor total bruto em vendas (não sendo zero). 
-- As colunas presentes no resultado devem ser cddep, nmdep, dtnasc e valor_total_vendas.
-- Observação: Apenas vendas com status concluído.
with total_bruto_v as (
	select v.cdvdd, sum(v.qtd * v.vrunt) as valor_total_vendas
	from tbvendas as v
	where v.status = 'Concluído'
	group by v.cdvdd
) 
select d.cddep, d.nmdep, d.dtnasc, t.valor_total_vendas 
	from tbdependente as d 
	left join total_bruto_v as t 
		on d.cdvdd = t.cdvdd
	order by t.valor_total_vendas
	limit 1 

-- Exercício 13
-- Apresente a query para listar os 10 produtos menos vendidos 
-- pelos canais de E-Commerce ou Matriz (Considerar apenas vendas concluídas).  
-- As colunas presentes no resultado devem ser cdpro, nmcanalvendas, nmpro e quantidade_vendas.
select v.cdpro, v.nmcanalvendas, v.nmpro, sum(v.qtd) as quantidade_vendas
	from tbvendas as v
	where v.status = 'Concluído' AND v.nmcanalvendas = 'Ecommerce' OR v.status = 'Concluído' AND v.nmcanalvendas = 'Matriz'
	group by v.cdpro, v.cdcanalvendas
	order by quantidade_vendas
	limit 10

-- Exercício 14
-- Apresente a query para listar o gasto médio por estado da federação. 
-- As colunas presentes no resultado devem ser estado e gastomedio. 
-- Considere apresentar a coluna gastomedio arredondada na segunda casa decimal e ordenado de forma decrescente.
-- Observação: Apenas vendas com status concluído.
select estado, round(avg(qtd * vrunt), 2) as gastomedio
	from tbvendas
	where status = 'Concluído'
	group by estado 
	order by gastomedio desc
	
-- Exercício 15
-- Apresente a query para listar os códigos das vendas identificadas como deletadas. 
-- Apresente o resultado em ordem crescente.

select cdven 
	from tbvendas 
	where deletado = 1 
	order by cdven 
	
-- Exercício 16
-- Apresente a query para listar a quantidade média vendida de cada produto agrupado por estado da federação. 
-- As colunas presentes no resultado devem ser estado e nmprod e quantidade_media. 
-- Considere arredondar o valor da coluna quantidade_media na quarta casa decimal. 
-- Ordene os resultados pelo estado (1º) e nome do produto (2º).
-- Obs: Somente vendas concluídas.
select estado, nmpro , round(avg(qtd), 4) as quantidade_media
	from tbvendas
	where status = 'Concluído'
	group by cdpro, estado 
	order by estado, nmpro
-- Resolução da lista de exercícios Linguagem SQL

-- Caso de estudo "Biblioteca"
-- Exercício 1
select * from livro where publicacao > '2014-01-01' order by cod

-- Exercício 2
select titulo, valor from livro order by valor desc limit 10

-- Exercício 3
select count(li.editora) as quantidade, ed.nome, e.estado, e.cidade
FROM livro as li
left join editora as ed
	on li.editora = ed.codeditora
left join endereco as e
	on ed.endereco = e.codendereco
group by li.editora
order by quantidade desc
limit 5

-- Exercício 4
select a.nome, a.codautor, a.nascimento, count(l.autor) as quantidade
from autor as a
left join livro as l
	on a.codautor = l.autor
group by a.codautor
order by replace(a.nome, 'Á', 'A') 

-- Exercício 5
select a.nome
from autor as a 
left join livro as l
	on a.codautor = l.autor
left join editora as ed
	on l.editora = ed.codeditora
left join endereco as en 
	on ed.endereco = en.codendereco
where estado not in ('RIO GRANDE DO SUL', 'PARANÁ')
group by a.nome  
order by a.nome  

-- Exercício 6
select a.codautor, a.nome, count(l.autor) as quantidade_publicacoes
from autor as a
left join livro as l
	on a.codautor = l.autor
group by a.codautor
order by quantidade_publicacoes desc 
limit 1 

-- Exercício 7
select a.nome
from autor as a
left join livro as l
	on a.codautor = l.autor
group by a.codautor  
having count(l.autor) == 0
order by a.nome
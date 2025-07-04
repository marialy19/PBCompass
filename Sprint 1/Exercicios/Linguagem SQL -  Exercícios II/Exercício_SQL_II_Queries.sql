-- Linguagem SQL - Exercícios II

-- Etapa 1

select l.cod as CodLivro, l.titulo as Titulo, l.autor as CodAutor, a.nome as NomeAutor, l.valor as Valor, l.editora as CodEditora, e.nome as NomeEditora 
from livro l 
left join autor a
	on l.autor = a.codautor
left join editora e
	on l.editora = e.codeditora
group by cod 
order by valor desc 
limit 10

-- Etapa 2

select * from livro 

select l.editora as CodEditora, e.nome as NomeEditora, count(editora) as QuantidadeLivros
from livro l
left join editora e
	on l.editora = e.codeditora 
group by l.editora 
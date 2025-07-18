def maiores_que_media(conteudo:dict)->list:
    media = sum(conteudo.values())/len(conteudo)

    lista_produtos = list(zip(conteudo, conteudo.values()))
    lista_maiores = []

    for n in lista_produtos:
        if lista_produtos[lista_produtos.index(n)][1] > media:
            lista_maiores.append(lista_produtos[lista_produtos.index(n)])

    lista_maiores = sorted(lista_maiores, key=lambda n : n[1])

    return lista_maiores

c = {
    "Pizza": 35.0, 
    "Carne": 25.0, 
    "Bicicleta": 70.5,
    "Coisa": 1.0,
    "Coisa2": 1.0,
    "Coisa3": 1.0
}

print(maiores_que_media(c))
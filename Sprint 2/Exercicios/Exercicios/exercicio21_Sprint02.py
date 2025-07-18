def conta_vogais(texto:str)-> int:

    checa_vogais = lambda texto : texto == 'a' or texto == 'e' or texto == 'i' or texto == 'o' or texto == 'u' or texto == 'A' or texto == 'E' or texto == 'I' or texto == 'O' or texto == 'U'
    vogais = list(filter(checa_vogais, texto))

    return len(vogais)

texto = 'Amazonia'

print(conta_vogais(texto))
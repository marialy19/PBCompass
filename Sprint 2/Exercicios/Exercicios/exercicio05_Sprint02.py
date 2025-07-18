import json

with open('person.json') as arquivoPessoa:
    conteudo = json.load(arquivoPessoa)
    print(conteudo)
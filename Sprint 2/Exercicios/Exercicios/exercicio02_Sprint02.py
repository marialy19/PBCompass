palavras = ['maça', 'arara', 'audio', 'radio', 'radar', 'moto']

for n in range(len(palavras)):
    if palavras[n][::-1] == palavras[n]:
        print(f'A palavra: {palavras[n]} é um palíndromo')
    else:
        print(f'A palavra: {palavras[n]} não é um palíndromo')
def soma(numeros):

    numeros_split = numeros.split(',')
    somados = sum(map(int, numeros_split))

    return somados

numeros = '1,3,4,6,10,76'

num_soma = soma(numeros)

print(num_soma)
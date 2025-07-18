with open('number.txt') as arquivo:
    arqValores = list(map(int, [*arquivo]))

numPares = lambda arqValores : arqValores % 2 == 0

pares = list(filter(numPares, arqValores))
pares = list(sorted(pares, reverse=True))

maiores_pares = []

for n in range(5):
    maiores_pares.append(pares[n])

soma_pares = sum(maiores_pares)

print(maiores_pares)
print(soma_pares)
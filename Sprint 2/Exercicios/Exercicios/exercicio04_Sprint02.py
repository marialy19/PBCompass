def duplicada(lista):

    lista2 = []
    if lista != set(lista):
        lista2.extend(set(lista))

    return lista2

if __name__ == '__main__':
    a = ['abc', 'abc', 'abc', '123', 'abc', '123', '123']

    nova_lista = duplicada(a)

    print(nova_lista)
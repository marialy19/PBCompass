class Pessoa:
    def __init__(self, num_id):
        self.__nome = ''
        self.id = num_id

    @property
    def nome(self):
        return self.__nome

    @nome.getter
    def nome(self):
        return self.__nome
    
    @nome.setter
    def nome(self, nome):
        self.__nome = nome
        
p1 = Pessoa(0)

p1.nome = 'Ana'

print(p1.nome)
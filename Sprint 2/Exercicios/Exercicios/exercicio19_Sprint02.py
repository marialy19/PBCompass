class Aviao:
    def __init__(self, mod, vel, cap):
        self.modelo = mod
        self.velocidade_maxima = vel
        self.cor = 'azul'
        self.capacidade = cap

    def lista(self):
        lista = [self.modelo, self.velocidade_maxima, self.capacidade, self.cor]
        return lista

a1 = Aviao('BOIENG456', 1500, 400)
a2 = Aviao('Embraer Praetor 600', 863, 14)
a3 = Aviao('Antonov An-2', 258, 12)

listaAvioes = [a1.lista(), a2.lista(), a3.lista()]

for i in range(len(listaAvioes)):
    print(f'O avião de modelo {listaAvioes[i][0]} possui uma velocidade máxima de {listaAvioes[i][1]}, capacidade para {listaAvioes[i][2]} passageiros e é da cor {listaAvioes[i][3]}.')
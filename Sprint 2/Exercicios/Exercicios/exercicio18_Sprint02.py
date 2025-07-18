class Ordenadora:
    def __init__(self, lista):
        self.listaBaguncada = lista

    def ordenacaoCrescente(self):
        lsc = self.listaBaguncada
        lsc.sort()
        return lsc

    def ordenacaoDecrescente(self):
        lsd = self.listaBaguncada
        lsd.sort(reverse=True)
        return lsd


crescente = Ordenadora([3,4,2,1,5])

decrescente = Ordenadora([9,7,6,8])

print(f"{crescente.ordenacaoCrescente()}")
print(f"{decrescente.ordenacaoDecrescente()}")
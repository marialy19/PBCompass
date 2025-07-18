class Passaro:
    def __init__(self, msgVoo, som):
        self.voo = msgVoo
        self.emitirSom = som

class Pato(Passaro):
    def voar(self):
        return self.voo
    
    def emitir_som(self):
        return self.emitirSom

class Pardal(Passaro):
    def voar(self):
        return self.voo
    
    def emitir_som(self):
        som = str(self.emitirSom)
        return som
    
p1 = Pato('Voando...', 'Quack Quack')
p2 = Pardal('Voando...', 'Piu Piu')

print('Pato')
print(p1.voar())
print('Pato emitindo som...')
print(p1.emitir_som())
print('Pardal')
print(p2.voar())
print('Pardal emitindo som...')
print(p2.emitir_som())
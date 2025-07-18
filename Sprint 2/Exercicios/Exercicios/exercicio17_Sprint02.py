class Calculo:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def soma(self):
        return self.x + self.y
    
    def sub(self):
        return self.x - self.y
    
n = Calculo(4, 5)

print(f"Somando: {n.x} + {n.y} = {n.soma()}")
print(f"Subtraindo: {n.x} - {n.y} = {n.sub()}")
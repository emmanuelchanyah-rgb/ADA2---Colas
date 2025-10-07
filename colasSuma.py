class Cola:
    def __init__(self, nombre):
        self.nombre = nombre
        self.elementos = []

    def encolar(self, valor):
        self.elementos.append(valor)

    def desencolar(self):
        if not self.esta_vacia():
            return self.elementos.pop(0)
        else:
            return None

    def esta_vacia(self):
        return len(self.elementos) == 0

    def mostrar(self):
        return f"{self.nombre}: {self.elementos}"

def sumar_colas(cola1, cola2):
    resultado = Cola("Cola Resultado")

    while not cola1.esta_vacia() and not cola2.esta_vacia():
        a = cola1.desencolar()
        b = cola2.desencolar()
        resultado.encolar(a + b)

    return resultado
colaA = Cola("Cola A")
colaB = Cola("Cola B")

for n in [3, 4, 2, 8, 12]:
    colaA.encolar(n)
for n in [6, 2, 9, 11, 3]:
    colaB.encolar(n)
colaResultado = sumar_colas(colaA, colaB)

print(f"{'Cola A':>8} {'Cola B':>10}   {'Cola Resultado':>15}")

for a, b, r in zip([3, 4, 2, 8, 12], [6, 2, 9, 11, 3], colaResultado.elementos):
    print(f"{a:>8} {b:>10} {r:>15}")
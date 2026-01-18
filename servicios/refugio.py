from modelos.animal import Animal

class Refugio:
    def __init__(self):
        self.animales = []

    def agregar(self, animal: Animal):
        self.animales.append(animal)

    def hacer_sonar_todos(self):
        for a in self.animales:
            print(a.nombre, a.hacer_sonido())
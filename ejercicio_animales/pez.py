from animal import Animal

class Pez(Animal):
    def __init__(self, nombre, habitad, reproduccion):
        super().__init__(nombre, habitad)
        self.reproduccion = reproduccion

    def get_reproduccion(self):
        return self.reproduccion

    def set_reproduccion(self, nuevo_tipo):
        self.reproduccion = nuevo_tipo

    def ver_info(self):
        super().ver_info()
        print(f"El tipo de reproduccion es: {self.reproduccion}")
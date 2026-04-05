from animal import Animal

class Escarabajo(Animal):
    def __init__(self, nombre, habitad, alimentarse):
        super().__init__(nombre, habitad)
        self.alimentarse = alimentarse

    def get_alimentarse(self):
        return self.alimentarse

    def set_alimentarse(self, nuevo_tipo):
        self.alimentarse = nuevo_tipo

    def ver_info(self):
        super().ver_info()
        print(f"El tipo de alimentacion es: {self.alimentarse}")
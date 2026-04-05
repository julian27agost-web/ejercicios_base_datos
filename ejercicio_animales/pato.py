from animal import Animal

class Pato(Animal):
    def __init__(self, nombre, habitad, comunicacion):
        super().__init__(nombre, habitad)
        self.comunicacion = comunicacion

    def get_comunicacion(self):
        return self.comunicacion

    def set_comunicacion(self, nuevo_tipo):
        self.comunicacion = nuevo_tipo

    def ver_info(self):
        super().ver_info()
        print(f"El tipo de comunicacion es: {self.comunicacion}")
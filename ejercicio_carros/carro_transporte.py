from carro import Carro

class Transporte(Carro):
    def __init__(self, modelo, color, capacidad):
        super().__init__(modelo, color)
        self.capacidad = capacidad

    def get_capacidad(self):
        return self.capacidad

    def set_capacidad(self, nuevo_tipo):
        self.capacidad = nuevo_tipo

    def ver_info(self):
        super().ver_info()
        print(f"La capacidad del vehiculo es: {self.capacidad}")
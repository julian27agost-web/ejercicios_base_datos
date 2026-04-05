from botella import Botella
class Plastico(Botella):
    def __init__(self, material, forma, tipo_reciclaje):
        super().__init__(material, forma)
        self.tipo_reciclaje = tipo_reciclaje

    def get_tipo_reciclaje(self):
        return self.tipo_reciclaje

    def set_tipo_reciclaje(self, nuevo_tipo):
        self.tipo_reciclaje = nuevo_tipo

    def ver_info(self):
        super().ver_info()
        print(f"tipo de reciclaje es: {self.tipo_reciclaje}")
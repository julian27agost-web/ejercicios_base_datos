from animal import Animal

class Caiman(Animal):
    def __init__(self, nombre, habitad, instinto):
        super().__init__(nombre, habitad)
        self.instinto = instinto

    def get_instinto(self):
        return self.instinto

    def set_instinto(self, nuevo_tipo):
        self.instinto = nuevo_tipo

    def ver_info(self):
        super().ver_info()
        print(f"El instinto del animal es: {self.instinto}")
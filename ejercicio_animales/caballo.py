from animal import Animal

class Caballo(Animal):
    def __init__(self, nombre, habitad, tamaño):
        super().__init__(nombre, habitad)
        self.tamaño = tamaño

    def get_tamaño(self):
        return self.tamaño

    def set_tamaño(self, nuevo_dato):
        self.tamaño = nuevo_dato

    def ver_info(self):
        super().ver_info()
        print(f"Tamaño es: {self.tamaño}")
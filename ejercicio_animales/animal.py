class Animal:
    def __init__(self, nombre, habitad):
        self.nombre = nombre
        self.habitad = habitad

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nuevo_dato):
        self.nombre = nuevo_dato

    def crear_animal(self):
        return "Animal creado"

    def ver_info(self):
        print(f"El nombre del animal es: {self.nombre}")
        print(f"El habitad del animal es: {self.habitad}")
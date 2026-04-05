class BaseDatosAnimales:
    def __init__(self):
        self.registros = []

    # CREATE
    def agregar(self, animal):
        self.registros.append(animal)

    # READ
    def ver_todos(self):
        for animal in self.registros:
            animal.ver_info()
            print("-----")

    # SEARCH
    def buscar(self, indice):
        return self.registros[indice]

    # UPDATE
    def actualizar_nombre(self, indice, nuevo_nombre):
        self.registros[indice].nombre = nuevo_nombre

    # DELETE
    def eliminar(self, indice):
        self.registros.pop(indice)
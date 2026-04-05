class BaseDatosCarros:
    def __init__(self):
        self.registros = []

    def agregar(self, carro):
        self.registros.append(carro)

    def ver_todos(self):
        for carro in self.registros:
            carro.ver_info()
            print("-----")

    def buscar(self, indice):
        return self.registros[indice]

    def actualizar_color(self, indice, nuevo_color):
        self.registros[indice].color = nuevo_color

    def eliminar(self, indice):
        self.registros.pop(indice)
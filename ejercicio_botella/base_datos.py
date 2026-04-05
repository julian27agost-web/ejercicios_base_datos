from botella import Botella
from botella_vidrio import Vidrio
from botella_plastico import Plastico

class BaseDatos:
    def __init__(self):
        self.registros = []   # aquí se guardan los objetos

    # CREATE
    def agregar(self, objeto):
        self.registros.append(objeto)

    # READ - ver todos
    def ver_todos(self):
        for registro in self.registros:
            registro.ver_info()
            print("---")

    # READ - buscar por índice
    def buscar(self, indice):
        return self.registros[indice]

    # UPDATE
    def actualizar_material(self, indice, nuevo_material):
        self.registros[indice].set_material(nuevo_material)

    # DELETE
    def eliminar(self, indice):
        self.registros.pop(indice)
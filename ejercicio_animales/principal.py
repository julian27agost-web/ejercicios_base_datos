from animal import Animal
from caballo import Caballo
from caiman import Caiman
from pez import Pez
from escarabajo import Escarabajo
from pato import Pato
from base_datos import BaseDatosAnimales

db = BaseDatosAnimales()

# Crear objetos
animal1 = Animal("Caballo", "Pradera")
animal2 = Caiman("Caiman", "Pantano", "Superdepredador")
animal3 = Pez("Pez", "Rios", "Oviparo")
animal4 = Escarabajo("Escarabajo", "Bosque", "Materia organica")
animal5 = Pato("Pato", "Laguna", "Graznidos")

# Guardar
db.agregar(animal1)
db.agregar(animal2)
db.agregar(animal3)
db.agregar(animal4)
db.agregar(animal5)

print("=== TODOS LOS ANIMALES ===")
db.ver_todos()

print("\n=== ACTUALIZAR ===")
db.actualizar_nombre(0, "Caballo Salvaje")
db.ver_todos()

print("\n=== ELIMINAR ===")
db.eliminar(2)
db.ver_todos()
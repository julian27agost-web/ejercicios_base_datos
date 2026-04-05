from carro import Carro
from carro_deportivo import Deportivo
from carro_transporte import Transporte
from carro_trabajo import Trabajo
from base_datos import BaseDatosCarros

db = BaseDatosCarros()

# Crear objetos
carro1 = Carro("M2009", "Negro")
carro2 = Transporte("M2012", "Blanco", "20 personas")
carro3 = Trabajo("M2019", "Blanco", "Diesel")

# Guardar
db.agregar(carro1)
db.agregar(carro2)
db.agregar(carro3)

print("=== TODOS ===")
db.ver_todos()

print("\n=== ACTUALIZAR ===")
db.actualizar_color(0, "Rojo")
db.ver_todos()

print("\n=== ELIMINAR ===")
db.eliminar(1)
db.ver_todos()
from botella_vidrio import Vidrio
from botella_plastico import Plastico
from base_datos import BaseDatos

bd = BaseDatos()

# CREATE
bd.agregar(Vidrio("Vidrio", "Cuadrada", "500ml"))
bd.agregar(Plastico("Plástico", "Cilíndrica", "PET 1"))

# READ
bd.ver_todos()

# UPDATE
bd.actualizar_material(0, "Vidrio Templado")

# DELETE
bd.eliminar(1)
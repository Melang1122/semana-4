from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante()

# Crear productos
p1 = Producto("Hamburguesa", 5.50, "Comida")
p2 = Producto("Coca Cola", 1.25, "Bebida")

# Crear clientes
c1 = Cliente("Isaias Castro", "0991111111")
c2 = Cliente("Amy Castro", "0982222222")

# Agregar al sistema
restaurante.agregar_producto(p1)
restaurante.agregar_producto(p2)

restaurante.agregar_cliente(c1)
restaurante.agregar_cliente(c2)

# Mostrar información
restaurante.mostrar_productos()
restaurante.mostrar_clientes()
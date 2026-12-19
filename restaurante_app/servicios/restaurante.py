# Clase Restaurante: se encarga de administrar los productos y los clientes
# Importamos las clases que estan en la carpeta modelos
from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    # Constructor: el restaurante empieza sin productos ni clientes
    def __init__(self, nombre, direccion):
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []   # aqui se guarda el menu
        self.clientes = []    # aqui se guardan los clientes registrados

    # Agrega un producto al menu, revisando que sea un objeto Producto
    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self.productos.append(producto)
        else:
            print("Solo se pueden agregar objetos de tipo Producto.")

    # Registra un cliente nuevo
    def registrar_cliente(self, cliente):
        if isinstance(cliente, Cliente):
            self.clientes.append(cliente)
        else:
            print("Solo se pueden registrar objetos de tipo Cliente.")

    # Busca un producto por su codigo y lo devuelve (o None si no existe)
    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    # Muestra el menu completo en consola
    def mostrar_menu(self):
        print(f"--- MENU DE {self.nombre.upper()} ---")
        for producto in self.productos:
            print(producto)   # aqui se usa el __str__ de Producto

    # Muestra la lista de clientes registrados
    def mostrar_clientes(self):
        print("--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)    # aqui se usa el __str__ de Cliente

    # Suma lo que tienen que pagar todos los clientes
    def total_ventas(self):
        total = 0
        for cliente in self.clientes:
            total += cliente.calcular_total()
        return total

    def __str__(self):
        return f"Restaurante {self.nombre} - {self.direccion}"

# Clase Cliente: representa a una persona que hace un pedido en el restaurante


class Cliente:
    # Constructor con los datos basicos del cliente
    def __init__(self, cedula, nombre, telefono):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.pedido = []   # lista donde se guardan los productos que pide el cliente

    # Metodo para agregar un producto al pedido del cliente
    def agregar_al_pedido(self, producto):
        if producto.disponible:
            self.pedido.append(producto)
            print(f"  {self.nombre} pidio: {producto.nombre}")
        else:
            print(f"  Lo sentimos {self.nombre}, {producto.nombre} esta agotado.")

    # Metodo que suma los precios de todo lo que pidio el cliente
    def calcular_total(self):
        total = 0
        for producto in self.pedido:
            total += producto.precio
        return total

    # Metodo para mostrar el detalle del pedido
    def mostrar_pedido(self):
        print(f"Pedido de {self.nombre}:")
        if not self.pedido:
            print("  (sin productos)")
        for producto in self.pedido:
            print(f"  - {producto.nombre}: ${producto.precio:.2f}")
        print(f"  Total a pagar: ${self.calcular_total():.2f}")

    # Representacion del cliente como texto
    def __str__(self):
        return f"{self.nombre} | Cedula: {self.cedula} | Telefono: {self.telefono}"

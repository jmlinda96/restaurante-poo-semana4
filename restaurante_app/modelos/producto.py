# Clase Producto: representa un plato o una bebida del restaurante


class Producto:
    # Constructor: se ejecuta cuando creamos un producto nuevo
    def __init__(self, codigo, nombre, categoria, precio):
        self.codigo = codigo          # codigo corto para identificar el producto
        self.nombre = nombre          # nombre del plato o bebida
        self.categoria = categoria    # por ejemplo: Plato fuerte, Bebida, Postre
        self.precio = precio          # precio en dolares
        self.disponible = True        # al inicio todos los productos estan disponibles

    # Metodo para marcar un producto como agotado
    def marcar_agotado(self):
        self.disponible = False

    # Metodo para volver a tener el producto disponible
    def reponer(self):
        self.disponible = True

    # __str__ define como se ve el producto cuando lo imprimimos
    def __str__(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} - {estado}"

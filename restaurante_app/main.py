# Archivo principal: desde aqui arranca el programa
# Importamos las clases desde sus carpetas
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Creamos el restaurante (objeto de la clase Restaurante)
    mi_restaurante = Restaurante("Sabor Amazonico", "Av. Alberto Zambrano, Puyo")
    print(mi_restaurante)
    print()

    # 2. Creamos algunos productos del menu
    p1 = Producto("P01", "Maito de tilapia", "Plato fuerte", 6.50)
    p2 = Producto("P02", "Seco de pollo", "Plato fuerte", 5.00)
    p3 = Producto("P03", "Jugo de naranjilla", "Bebida", 1.50)
    p4 = Producto("P04", "Chicha de chonta", "Bebida", 2.00)
    p5 = Producto("P05", "Torta de guineo", "Postre", 2.25)

    # 3. Agregamos los productos al restaurante
    for producto in [p1, p2, p3, p4, p5]:
        mi_restaurante.agregar_producto(producto)

    # Marcamos un producto como agotado para probar ese metodo
    p4.marcar_agotado()

    mi_restaurante.mostrar_menu()
    print()

    # 4. Creamos clientes y los registramos
    c1 = Cliente("1600000001", "Ana Torres", "0991111111")
    c2 = Cliente("1600000002", "Carlos Vega", "0982222222")
    mi_restaurante.registrar_cliente(c1)
    mi_restaurante.registrar_cliente(c2)

    mi_restaurante.mostrar_clientes()
    print()

    # 5. Los clientes hacen sus pedidos usando los codigos del menu
    print("--- PEDIDOS ---")
    c1.agregar_al_pedido(mi_restaurante.buscar_producto("P01"))
    c1.agregar_al_pedido(mi_restaurante.buscar_producto("P03"))
    c2.agregar_al_pedido(mi_restaurante.buscar_producto("P02"))
    c2.agregar_al_pedido(mi_restaurante.buscar_producto("P04"))  # este esta agotado
    c2.agregar_al_pedido(mi_restaurante.buscar_producto("P05"))
    print()

    # 6. Mostramos el detalle de cada pedido
    c1.mostrar_pedido()
    c2.mostrar_pedido()
    print()

    # 7. Total vendido en el dia
    print(f"Total de ventas del dia: ${mi_restaurante.total_ventas():.2f}")


# Esta condicion hace que main() se ejecute solo cuando corremos este archivo
if __name__ == "__main__":
    main()

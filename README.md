# Sistema básico de gestión de restaurante en Python (POO)

**Estudiante:** Juana Herlinda Mendoza Mendoza
**Carrera:** Tecnologías de la Información – Modalidad en línea
**Asignatura:** Programación Orientada a Objetos – Paralelo F
**Universidad:** Universidad Estatal Amazónica (UEA)
**Tarea:** Semana 4 – Organización modular de un proyecto Python

## Descripción del sistema

Este proyecto simula de forma sencilla el funcionamiento de un restaurante llamado *Sabor Amazónico*. El programa permite registrar los productos del menú (platos, bebidas y postres), registrar clientes, hacer pedidos y calcular cuánto debe pagar cada cliente y el total vendido en el día. También se puede marcar un producto como agotado, y el sistema avisa si un cliente intenta pedirlo.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

- **modelos/producto.py:** tiene la clase `Producto`, con código, nombre, categoría, precio y disponibilidad. Incluye métodos para marcar un producto como agotado o reponerlo, y el método `__str__()` para mostrarlo como texto.
- **modelos/cliente.py:** tiene la clase `Cliente`, con cédula, nombre, teléfono y su pedido. Sus métodos permiten agregar productos al pedido, calcular el total y mostrar el detalle.
- **servicios/restaurante.py:** tiene la clase `Restaurante`, que administra la lista de productos y de clientes. Permite agregar productos, registrar clientes, buscar productos por código, mostrar el menú y los clientes, y calcular el total de ventas.
- **main.py:** es el punto de arranque. Aquí se crean los objetos (restaurante, productos y clientes), se agregan al servicio y se muestra todo en consola.

## Cómo ejecutarlo

Desde la carpeta `restaurante_app`:

```
python main.py
```

## Reflexión

Al hacer este proyecto entendí que modularizar el software es como organizar bien una casa: cada cosa tiene su lugar. Si todo el código estuviera en un solo archivo, sería difícil encontrar errores o hacer cambios. Al separar los modelos (Producto y Cliente) del servicio (Restaurante) y del archivo principal, cada parte tiene una sola responsabilidad. Así, si mañana quiero agregar un dato nuevo al producto, solo modifico `producto.py` sin tocar lo demás. Además, el código se puede reutilizar y es más fácil de entender cuando se trabaja en equipo.

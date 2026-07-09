# Restaurante App - Semana 7

## Nombre del estudiante

Diego Benancio Pluas Arriaga

---

## Descripción del sistema

Este proyecto consiste en un sistema básico de gestión para un restaurante desarrollado en Python utilizando Programación Orientada a Objetos (POO). El sistema permite registrar, listar y buscar productos y clientes mediante un menú interactivo ejecutado desde la consola.

El objetivo del proyecto es aplicar los conceptos aprendidos durante la Semana 7, como el uso de constructores, decoradores, propiedades (@property), setters (@setter), clases de datos (@dataclass) y una estructura modular organizada por carpetas.

---

## Estructura del proyecto

El proyecto se encuentra organizado de la siguiente manera:

```
restaurante_app_semana7/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
└── README.md
```

La carpeta **modelos** contiene las clases que representan las entidades del sistema.

La carpeta **servicios** contiene la clase encargada de administrar los productos y clientes.

El archivo **main.py** es el punto de inicio del programa y contiene el menú interactivo.

---

## Uso del constructor en la clase Producto

La clase **Producto** utiliza un constructor tradicional mediante el método `__init__()`, el cual permite crear objetos con la información ingresada por el usuario desde la consola.

Cada vez que se registra un producto, el constructor recibe el nombre, la categoría, el precio y la disponibilidad para crear un nuevo objeto.

---

## Uso de @property y @setter

La clase **Producto** utiliza el decorador `@property` para acceder de forma controlada a los atributos.

También utiliza `@setter` para validar la información antes de almacenarla, verificando que:

- El nombre del producto no esté vacío.
- La categoría no esté vacía.
- El precio sea mayor que cero.

Estas validaciones ayudan a mantener la integridad de la información registrada.

---

## Uso de @dataclass en la clase Cliente

La clase **Cliente** fue implementada utilizando el decorador `@dataclass`, lo que permite generar automáticamente el constructor y simplificar la definición de la clase.

Los datos almacenados para cada cliente son:

- Nombre
- Correo electrónico
- ID del cliente

---

## Descripción del menú interactivo

El sistema presenta un menú interactivo que permite realizar las siguientes operaciones:

1. Registrar producto.
2. Listar productos.
3. Buscar producto.
4. Registrar cliente.
5. Listar clientes.
6. Buscar cliente.
7. Salir del sistema.

Los objetos se crean utilizando la información ingresada por el usuario mediante la función `input()`.

---

## Reflexión

El desarrollo de esta actividad permitió comprender la importancia de organizar un proyecto utilizando Programación Orientada a Objetos y una estructura modular. Además, se reforzó el uso de constructores para crear objetos, el empleo de decoradores como `@property` y `@setter` para validar información, y la utilización de `@dataclass` para simplificar la creación de clases. También se evidenció cómo un menú interactivo permite construir aplicaciones más dinámicas y fáciles de utilizar.

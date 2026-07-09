# Clase que representa un producto del restaurante

class Producto:
    def __init__(self, nombre, categoria, precio, disponible):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    # Propiedad para obtener el nombre
    @property
    def nombre(self):
        return self.__nombre

    # Setter para validar el nombre
    @nombre.setter
    def nombre(self, nombre):
        if nombre.strip() == "":
            raise ValueError("El nombre del producto no puede estar vacío.")
        self.__nombre = nombre

    # Propiedad para obtener la categoría
    @property
    def categoria(self):
        return self.__categoria

    # Setter para validar la categoría
    @categoria.setter
    def categoria(self, categoria):
        if categoria.strip() == "":
            raise ValueError("La categoría no puede estar vacía.")
        self.__categoria = categoria

    # Propiedad para obtener el precio
    @property
    def precio(self):
        return self.__precio

    # Setter para validar el precio
    @precio.setter
    def precio(self, precio):
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self.__precio = precio

    # Método para mostrar la información del producto
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        return (
            f"Nombre: {self.nombre}\n"
            f"Categoría: {self.categoria}\n"
            f"Precio: ${self.precio:.2f}\n"
            f"Estado: {estado}"
        )
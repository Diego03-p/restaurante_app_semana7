# Clase que administra los productos y clientes del restaurante

class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []

    # Método para registrar un producto
    def registrar_producto(self, producto):
        self.productos.append(producto)

    # Método para listar los productos
    def listar_productos(self):
        if not self.productos:
            print("\nNo hay productos registrados.")
        else:
            print("\n===== LISTA DE PRODUCTOS =====")
            for producto in self.productos:
                print(producto.mostrar_informacion())
                print("-" * 35)

    # Método para buscar un producto por nombre
    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    # Método para registrar un cliente
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Método para listar los clientes
    def listar_clientes(self):
        if not self.clientes:
            print("\nNo hay clientes registrados.")
        else:
            print("\n===== LISTA DE CLIENTES =====")
            for cliente in self.clientes:
                print(f"ID: {cliente.id_cliente}")
                print(f"Nombre: {cliente.nombre}")
                print(f"Correo: {cliente.correo}")
                print("-" * 35)

    # Método para buscar un cliente por nombre
    def buscar_cliente(self, nombre):
        for cliente in self.clientes:
            if cliente.nombre.lower() == nombre.lower():
                return cliente
        return None
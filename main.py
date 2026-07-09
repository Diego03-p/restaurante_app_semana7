# Importación de las clases del proyecto
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Función principal del programa
def main():

    restaurante = Restaurante()

    while True:

        print("\n========================================")
        print("      SISTEMA DE RESTAURANTE")
        print("========================================")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Buscar producto")
        print("----------------------------------------")
        print("4. Registrar cliente")
        print("5. Listar clientes")
        print("6. Buscar cliente")
        print("----------------------------------------")
        print("7. Salir")

        opcion = input("\nSeleccione una opción: ")

        # Registrar producto
        if opcion == "1":

            try:
                nombre = input("Nombre del producto: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                disponible = input("¿Está disponible? (s/n): ").strip().lower() == "s"

                producto = Producto(nombre, categoria, precio, disponible)
                restaurante.registrar_producto(producto)

                print("\nProducto registrado correctamente.")

            except ValueError as error:
                print(f"\nError: {error}")

        # Listar productos
        elif opcion == "2":
            restaurante.listar_productos()

        # Buscar producto
        elif opcion == "3":

            nombre = input("Ingrese el nombre del producto: ")

            producto = restaurante.buscar_producto(nombre)

            if producto:
                print("\nProducto encontrado")
                print(producto.mostrar_informacion())
            else:
                print("\nProducto no encontrado.")

        # Registrar cliente
        elif opcion == "4":

            try:
                nombre = input("Nombre del cliente: ")
                correo = input("Correo electrónico: ")
                id_cliente = int(input("ID del cliente: "))

                cliente = Cliente(nombre, correo, id_cliente)
                restaurante.registrar_cliente(cliente)

                print("\nCliente registrado correctamente.")

            except ValueError:
                print("\nError: El ID del cliente debe ser un número entero.")

        # Listar clientes
        elif opcion == "5":
            restaurante.listar_clientes()

        # Buscar cliente
        elif opcion == "6":

            nombre = input("Ingrese el nombre del cliente: ")

            cliente = restaurante.buscar_cliente(nombre)

            if cliente:
                print("\nCliente encontrado")
                print(f"ID: {cliente.id_cliente}")
                print(f"Nombre: {cliente.nombre}")
                print(f"Correo: {cliente.correo}")
            else:
                print("\nCliente no encontrado.")

        # Salir
        elif opcion == "7":

            print("\nGracias por utilizar el sistema.")
            break

        else:
            print("\nOpción no válida.")


# Punto de inicio del programa
if __name__ == "__main__":
    main()
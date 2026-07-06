from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def mostrar_menu():
    """
    Muestra el menú principal del sistema.
    """

    print("\n========================================")
    print("      SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("========================================")
    print("1. Registrar platillo")
    print("2. Registrar bebida")
    print("3. Mostrar productos")
    print("4. Cargar productos de ejemplo")
    print("5. Salir")
    print("========================================")


def registrar_platillo(restaurante):
    """
    Solicita los datos de un platillo y lo registra.
    """

    print("\n=== REGISTRAR PLATILLO ===")

    nombre = input("Nombre: ")

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("\nError: El precio debe ser un número.")
        return

    disponible = input("¿Está disponible? (S/N): ").upper() == "S"

    tipo = input("Tipo de platillo: ")

    platillo = Platillo(
        nombre,
        precio,
        disponible,
        tipo
    )

    restaurante.registrar_producto(platillo)


def registrar_bebida(restaurante):
    """
    Solicita los datos de una bebida y la registra.
    """

    print("\n=== REGISTRAR BEBIDA ===")

    nombre = input("Nombre: ")

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("\nError: El precio debe ser un número.")
        return

    disponible = input("¿Está disponible? (S/N): ").upper() == "S"

    try:
        volumen = int(input("Volumen (ml): "))
    except ValueError:
        print("\nError: El volumen debe ser un número entero.")
        return

    bebida = Bebida(
        nombre,
        precio,
        disponible,
        volumen
    )

    restaurante.registrar_producto(bebida)


def cargar_productos(restaurante):
    """
    Registra automáticamente dos platillos y dos bebidas.
    """

    restaurante.registrar_producto(
        Platillo("Hamburguesa Clásica", 6.50, True, "Comida rápida")
    )

    restaurante.registrar_producto(
        Platillo("Ensalada César", 5.75, True, "Entrada")
    )

    restaurante.registrar_producto(
        Bebida("Jugo de Naranja", 2.50, True, 500)
    )

    restaurante.registrar_producto(
        Bebida("Gaseosa", 1.75, False, 355)
    )

    print("\nProductos de ejemplo cargados correctamente.")


def main():
    """
    Punto de entrada del sistema.
    """

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            registrar_platillo(restaurante)

        elif opcion == "2":

            registrar_bebida(restaurante)

        elif opcion == "3":

            restaurante.mostrar_productos()

        elif opcion == "4":

            cargar_productos(restaurante)

        elif opcion == "5":

            print("\nGracias por utilizar el sistema.")
            break

        else:

            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
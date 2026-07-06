class Producto:
    """
    Representa un producto general del restaurante.

    Esta clase demuestra el uso de atributos, constructor,
    encapsulación mediante getter y setter, y métodos.
    """

    def __init__(self, nombre, precio, disponible):
        """
        Inicializa un nuevo producto.

        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.
            disponible (bool): Disponibilidad del producto.
        """
        self.nombre = nombre
        self.__precio = precio
        self.disponible = disponible

    def obtener_precio(self):
        """
        Devuelve el precio del producto.

        Returns:
            float: Precio del producto.
        """
        return self.__precio

    def cambiar_precio(self, precio):
        """
        Actualiza el precio del producto.

        Args:
            precio (float): Nuevo precio del producto.
        """
        if precio > 0:
            self.__precio = precio
        else:
            print("Error: El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        """
        Muestra la información del producto.

        Este método será sobrescrito por las clases hijas
        para demostrar el concepto de polimorfismo.
        """
        print("\n=== PRODUCTO ===")
        print(f"Nombre        : {self.nombre}")
        print(f"Precio        : ${self.__precio:.2f}")
        print(f"Disponible    : {'Sí' if self.disponible else 'No'}")
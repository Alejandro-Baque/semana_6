from modelos.producto import Producto


class Platillo(Producto):
    """
    Representa un platillo del restaurante.

    Hereda los atributos y métodos de la clase Producto e incorpora
    información propia del platillo.
    """

    def __init__(self, nombre, precio, disponible, tipo_platillo):
        """
        Inicializa un nuevo platillo.

        Args:
            nombre (str): Nombre del platillo.
            precio (float): Precio del platillo.
            disponible (bool): Disponibilidad del platillo.
            tipo_platillo (str): Tipo de platillo.
        """
        super().__init__(nombre, precio, disponible)
        self.tipo_platillo = tipo_platillo

    def mostrar_informacion(self):
        """
        Muestra la información del platillo.

        Sobrescribe el método de la clase Producto para demostrar
        el concepto de polimorfismo.
        """
        print("\n=== PLATILLO ===")
        print(f"Nombre        : {self.nombre}")
        print(f"Precio        : ${self.obtener_precio():.2f}")
        print(f"Disponible    : {'Sí' if self.disponible else 'No'}")
        print(f"Tipo          : {self.tipo_platillo}")
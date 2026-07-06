from modelos.producto import Producto


class Bebida(Producto):
    """
    Representa una bebida del restaurante.

    Hereda los atributos y métodos de la clase Producto e incorpora
    información propia de la bebida.
    """

    def __init__(self, nombre, precio, disponible, volumen_ml):
        """
        Inicializa una nueva bebida.

        Args:
            nombre (str): Nombre de la bebida.
            precio (float): Precio de la bebida.
            disponible (bool): Disponibilidad de la bebida.
            volumen_ml (int): Volumen de la bebida en mililitros.
        """
        super().__init__(nombre, precio, disponible)
        self.volumen_ml = volumen_ml

    def mostrar_informacion(self):
        """
        Muestra la información de la bebida.

        Sobrescribe el método de la clase Producto para demostrar
        el concepto de polimorfismo.
        """
        print("\n=== BEBIDA ===")
        print(f"Nombre        : {self.nombre}")
        print(f"Precio        : ${self.obtener_precio():.2f}")
        print(f"Disponible    : {'Sí' if self.disponible else 'No'}")
        print(f"Volumen       : {self.volumen_ml} ml")
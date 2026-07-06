class Restaurante:
    """
    Gestiona los productos del restaurante.

    Esta clase pertenece a la capa de servicios y se encarga
    de administrar los productos registrados.
    """

    def __init__(self):
        """
        Inicializa la lista de productos.
        """
        self.productos = []

    def registrar_producto(self, producto):
        """
        Registra un nuevo producto.

        Args:
            producto (Producto): Objeto de tipo Producto.
        """
        self.productos.append(producto)
        print("\nProducto registrado correctamente.")

    def mostrar_productos(self):
        """
        Muestra todos los productos registrados.
        """
        print("\n========== PRODUCTOS ==========")

        if not self.productos:
            print("No existen productos registrados.")
            return

        print("\nDemostración del polimorfismo:\n")

        for producto in self.productos:
            producto.mostrar_informacion()
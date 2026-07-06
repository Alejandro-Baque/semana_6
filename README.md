# 🍽️ Sistema de Gestión de Restaurante

## 📖 Descripción

Este proyecto consiste en el desarrollo de un sistema básico para la gestión de productos de un restaurante utilizando **Programación Orientada a Objetos (POO)** en Python.

El sistema permite registrar y administrar productos del restaurante mediante una estructura modular, aplicando conceptos fundamentales de la POO como herencia, encapsulación y polimorfismo.

Este proyecto fue desarrollado como parte de la asignatura de **Programación Orientada a Objetos**.

---

## 🎯 Objetivos de aprendizaje

- Aplicar el paradigma de Programación Orientada a Objetos.
- Implementar herencia entre clases.
- Utilizar encapsulación para proteger atributos.
- Aplicar polimorfismo mediante la sobrescritura de métodos.
- Organizar un proyecto Python utilizando una estructura modular.
- Utilizar buenas prácticas de programación y documentación.

---

## 📂 Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── platillo.py
│   ├── producto.py
│   └── bebida.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
│
└── README.md
```

---

## ⚙️ Funcionalidades

El sistema permite:

- Registrar platillos.
- Registrar bebidas.
- Mostrar todos los productos registrados.
- Cargar productos de ejemplo.
- Administrar los productos mediante una clase de servicio.
- Validar que el precio sea mayor que cero.
- Aplicar herencia entre Producto, Platillo y Bebida.
- Aplicar encapsulación mediante un atributo privado.
- Demostrar polimorfismo al mostrar la información de los productos.

---

## 🧩 Conceptos de Programación Orientada a Objetos aplicados

### ✔ Herencia

Las clases **Platillo** y **Bebida** heredan de la clase **Producto**, reutilizando sus atributos y métodos mediante el uso de `super()`.

### ✔ Encapsulación

El atributo **precio** se encuentra encapsulado como atributo privado (`__precio`) y se controla mediante los métodos:

- `obtener_precio()`
- `cambiar_precio()`

### ✔ Polimorfismo

Las clases **Platillo** y **Bebida** sobrescriben el método:

```python
mostrar_informacion()
```

permitiendo mostrar información diferente según el tipo de producto.

---

## 💻 Tecnologías utilizadas

- Python 3
- Visual Studio Code
- Git
- GitHub

---

## ▶️ Ejecución del proyecto

1. Clonar el repositorio.

2. Acceder a la carpeta del proyecto.

3. Ejecutar:

```bash
python main.py
```

---

## 🖥️ Menú del sistema

```
========================================
      SISTEMA DE GESTIÓN DE RESTAURANTE
========================================
1. Registrar platillo
2. Registrar bebida
3. Mostrar productos
4. Cargar productos de ejemplo
5. Salir
========================================
```

---

## 📌 Ejemplo de salida

```
========== PRODUCTOS ==========

=== PLATILLO ===
Nombre        : Hamburguesa Clásica
Precio        : $6.50
Disponible    : Sí
Tipo          : Comida rápida

=== BEBIDA ===
Nombre        : Jugo de Naranja
Precio        : $2.50
Disponible    : Sí
Volumen       : 500 ml
```

---

## 👨‍💻 Autor

**Alejandro Baque**

Proyecto desarrollado con fines académicos para la asignatura de **Programación Orientada a Objetos**.
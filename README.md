# Tienda Django - Sistema de Gestión de Catálogo

Este proyecto es una aplicación web desarrollada con **Django** para la gestión de un inventario de productos y categorías. Fue desarrollado como parte de la Evaluación 1 de Tecnologías del Lado del Servidor (Backend).

## 🚀 Características del Proyecto

Cumpliendo con los requerimientos funcionales solicitados:

* **CRUD Completo de Productos:**
    * Crear productos con detalles técnicos (Formsets).
    * Listar productos en tarjetas con diseño responsivo.
    * Editar información y especificaciones.
    * Eliminar productos con confirmación de seguridad.
* **Gestión de Categorías:**
    * Panel de administración para crear, editar y borrar categorías.
* **Buscador y Filtros Avanzados:**
    * Barra de búsqueda por nombre (parámetro `GET`).
    * Filtro desplegable por categoría (parámetro `GET`).
* **Vista de Detalle:**
    * Página exclusiva para ver la descripción completa y ficha técnica del producto.
* **Interfaz Gráfica:**
    * Estilizado con **Bootstrap 5** para una experiencia de usuario limpia y moderna.

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Framework:** Django 6.0.1
* **Base de Datos:** SQLite3
* **Frontend:** HTML5, CSS3, Bootstrap 5.3
* **Control de Versiones:** Git / GitHub

## ⚙️ Instalación y Ejecución Local

Sigue estos pasos para probar el proyecto en tu entorno local:

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/TU_USUARIO/evaluacion_django_diego.git](https://github.com/TU_USUARIO/evaluacion_django_diego.git)
    cd evaluacion_django_diego
    ```

2.  **Crear y activar el entorno virtual:**
    ```bash
    # En Windows:
    python -m venv .venv
    .\.venv\Scripts\activate

    # En Mac/Linux:
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Instalar Django:**
    ```bash
    pip install django
    ```

4.  **Preparar la Base de Datos:**
    *(El archivo db.sqlite3 ya viene incluido con datos de prueba, pero si deseas reiniciar, ejecuta:)*
    ```bash
    python manage.py migrate
    ```

5.  **Ejecutar el Servidor:**
    ```bash
    python manage.py runserver
    ```

6.  **Acceder a la Web:**
    Abre tu navegador favorito e ingresa a:
    👉 `http://127.0.0.1:8000/`

## 📂 Estructura del Proyecto

* `tienda/`: Configuración principal del proyecto (`settings.py`, `urls.py`).
* `catalogo/`: Aplicación principal.
    * `models.py`: Definición de Producto, Categoria y DetalleProducto.
    * `views.py`: Lógica de las vistas (CRUD, Filtros, Buscador).
    * `forms.py`: Formularios y Formsets.
    * `templates/catalogo/`: Archivos HTML.
* `db.sqlite3`: Base de datos local.
* `manage.py`: Script de gestión de Django.

## 📋 Validaciones Implementadas

* Nombres de categorías únicos.
* Precios y Stock con valores positivos.
* Protección CSRF en todos los formularios.

---
**Autor:** Diego
**Asignatura:** Backend Django Avanzado

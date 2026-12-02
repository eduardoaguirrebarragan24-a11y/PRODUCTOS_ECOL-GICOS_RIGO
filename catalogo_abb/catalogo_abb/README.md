# Catálogo de productos con árbol binario de búsqueda

Aplicación web académica desarrollada con **Python 3**, **web.py**, **SQLite** y arquitectura **MVC**. El sistema administra productos tecnológicos mediante un árbol binario de búsqueda (ABB).

## Requisitos

- Python 3.10 o superior.
- pip.

## Instalación y ejecución

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Abre `http://localhost:8080` en el navegador. La ruta `/health` responde `OK` para comprobar que el servidor está activo.

## Funciones

- **Insertar:** registra un producto con código único.
- **Buscar:** localiza un producto por su código usando el ABB.
- **Eliminar:** elimina por código y contempla los tres casos de eliminación de un ABB: hoja, un hijo y dos hijos.
- **Recorrer:** muestra los recorridos inorden, preorden y postorden.
- **Persistencia:** SQLite conserva los productos; el ABB se reconstruye al iniciar la aplicación.

## Organización MVC

```text
catalogo_abb/
├── app.py
├── requirements.txt
├── README.md
├── controllers/
│   └── product_controller.py
├── models/
│   ├── product.py
│   ├── binary_search_tree.py
│   └── product_repository.py
├── views/
│   └── templates/
│       ├── layout.html
│       ├── index.html
│       ├── add_product.html
│       ├── search_product.html
│       ├── delete_product.html
│       └── traversals.html
├── tests/
│   ├── test_bst.py
│   └── test_controller.py
└── data/
    └── products.db (se crea automáticamente)
```

- **Models:** entidad `Product`, nodo `TreeNode`, estructura `BinarySearchTree` y repositorio SQLite.
- **Views:** plantillas HTML que presentan el catálogo, formularios y recorridos.
- **Controllers:** `ProductController` coordina las operaciones y valida la información.
- **app.py:** define las rutas web.py y conecta las capas MVC.

## ¿Cómo se organiza el ABB?

La clave de comparación es el **código del producto**, convertido a mayúsculas. Los códigos menores se colocan a la izquierda y los mayores a la derecha. Por tanto, el recorrido inorden devuelve los productos ordenados alfabéticamente por código.

La clase `BinarySearchTree` encapsula la raíz y el tamaño del árbol. La entidad `Product` es inmutable después de construirse. La lógica del árbol no depende de web.py ni de SQLite.

## Pruebas

Desde la carpeta raíz del proyecto:

```bash
python -m unittest discover -s tests -v
```

Las pruebas cubren inserción, códigos duplicados, búsqueda, recorridos, eliminación en sus tres casos, validación de datos y persistencia.

## Subir a GitHub

Crea un repositorio vacío en GitHub y ejecuta desde esta carpeta:

```bash
git init
git add .
git commit -m "Sistema de catálogo con árbol binario de búsqueda"
git branch -M main
git remote add origin https://github.com/USUARIO/NOMBRE-REPOSITORIO.git
git push -u origin main
```

Reemplaza `USUARIO` y `NOMBRE-REPOSITORIO` por los datos de tu repositorio. No se incluye la base de datos local; se crea automáticamente al ejecutar la aplicación.

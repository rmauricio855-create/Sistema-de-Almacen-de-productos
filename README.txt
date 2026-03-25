Sistema de almacen de productos

Descripcion:
Aplicación desarrollada en Python con PyQt5 para la gestión de un almacén de productos. 
Permite agregar, editar y eliminar productos, así como registrar movimientos de entrada y salida, 
almacenando la información en archivos JSON para mantener la persistencia de los datos.

Funcionalidades:
- Registro de nuevos productos
- Edición de productos existentes
- Eliminación de productos
- Registro de movimientos de entrada y salida
- Almacenamiento de datos en archivos JSON
- Consulta de historial de movimientos
- Interfaz gráfica desarrollada con PyQt5

Estructura del proyecto:
|
|--README.md
|
|--Main.spec
|
|--Main.py
|
|--Metodos
|   |--Abrir_historial.py
|   |--Agregar_producto.py
|   |--Buscar_producto.py
|   |--Editar_producto.py
|   |--Eliminar_producto.py
|   |--Entradas_y_salidas.py
|   |--Menu_Supervisor
|   |--Productos
|
|--build
|
|--app
|   |--Almacen.exe
|        |--Archivos
|            |--Historial_entradas_y_salidas.json
|            |--productos.json
|
|--__pycache__


Como ejecutar el proyecto:

Opción 1: Ejecutar con archivo ejecutable (.exe)

1. Ir a la carpeta `app/`
2. Ejecutar el archivo `almacen.exe`

Nota:
Asegúrate de que la carpeta `Archivos/` esté en la misma ubicación que el ejecutable.


Opción 2:Ejecutar con Python

1. Clonar el repositorio:

2. Entrar a la carpeta del proyecto:
cd Sistema de almacen de productos

3. Instalar dependencias:
pip install -r requirements.txt

4. Ejecutar el programa:
python main.py


Tecnologias:
- Python
- PyQt5 (interfaz gráfica)
- JSON (almacenamiento de datos)


Autor: 
Mauricio Rocha  
Ingeniero Químico | Desarrollador en formación  





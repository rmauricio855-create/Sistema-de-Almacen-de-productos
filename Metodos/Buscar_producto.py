import json, os, sys
from PyQt5.QtWidgets import QWidget, QPushButton, QLabel, QLineEdit
from PyQt5.QtGui import QFont, QIntValidator

if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(__file__)

ruta = os.path.join(base_path, "Archivos", "productos.json")

class BuscarProducto(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Almacen de Productos")
        self.resize(400, 200)

        
        self.label_titulo = QLabel("Buscar producto", self)
        self.label_titulo.setFont(QFont("Arial", 16))
        self.label_titulo.adjustSize()
        self.label_titulo.move((self.width() - self.label_titulo.width()) // 2, 0)
          
        self.label_id = QLabel("Dime el Id del producto: ", self)
        self.label_id.setFont(QFont("Arial", 12))
        self.label_id.adjustSize()
        self.label_id.move(30, 40)

        self.texto_id = QLineEdit(self)
        self.texto_id.resize(100, 25)
        self.texto_id.move(250,35)
        self.texto_id.setFont(QFont("Arial", 10))

        val_cantidad = QIntValidator(1, 999999, self)
        self.texto_id.setValidator(val_cantidad)
        
        self.label_producto = QLabel("Nombre:\n"
                                        "Precio:\n"
                                        "Cantidad: ", self)
        self.label_producto.setFont(QFont("Arial", 12))
        self.label_producto.move(30, 85)


        self.label_error = QLabel("", self)
        self.label_error.setFont(QFont("Arial", 12))
        self.label_error.setGeometry(30, 60, 340, 25)
        self.label_error.setStyleSheet("color: red;")


        self.boton_aceptar = QPushButton("Aceptar", self)
        self.boton_salir = QPushButton("Salir", self)
        
        self.boton_aceptar.resize(70, 35)
        self.boton_salir.resize(70,35)
        
        espacio= 20
        ancho_total= espacio + self.boton_aceptar.width() + self.boton_salir.width()
        inicio_ancho = (self.width() - ancho_total)//2
        
        self.boton_aceptar.move(inicio_ancho, 150)
        self.boton_salir.move(inicio_ancho + espacio + self.boton_salir.width() ,150)
        
        self.boton_aceptar.clicked.connect(self.buscar_opcion)
        self.boton_salir.clicked.connect(self.menu_supervisor)
        
        self.boton_aceptar.setFont(QFont("Arial", 12))
        self.boton_salir.setFont(QFont("Arial", 12))
        
        self.texto_id.returnPressed.connect(self.boton_aceptar.click)

    def buscar_opcion(self):
        with open(ruta, "r", encoding="utf-8") as archivo:
            productos = json.load(archivo)
            
        n_id = self.texto_id.text().strip()


        self.texto_id.setStyleSheet("")
        self.label_error.setStyleSheet("color: red;")
        self.label_error.setText("")

        error = False

    
        if n_id == "":
            self.texto_id.setStyleSheet("border: 2px solid red;")
            error = True

        if error:
            self.label_error.setText("Dato erróneo: corrige los campos en rojo")
            return

        n_id = int(n_id)
        
        encontrado = False
        for p in productos:
            if p["id"] == n_id:
                self.label_error.setStyleSheet("color: green;")
                self.label_error.setText("El producto se encontro correctamente")
                
                self.label_producto.setText(f"Nombre: {p['nombre']}\n"
                                            f"Precio: {p['precio']}\n"
                                            f"Cantidad: {p['cantidad']}")
                self.label_producto.adjustSize()
                encontrado = True

        if encontrado == False:
            self.label_error.setStyleSheet("color: red;")
            self.label_error.setText("No se encontro el producto")
            self.label_producto.setText("")
        

        self.texto_id.clear()
        
        self.texto_id.setFocus()

    
    def menu_supervisor(self):
        from Metodos.Menu_Supervisor import MenuSupervisor
        self.menu = MenuSupervisor()
        self.menu.show()
        self.close()
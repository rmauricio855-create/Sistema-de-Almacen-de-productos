import json, os, sys
from PyQt5.QtWidgets import QWidget, QPushButton, QLabel, QLineEdit
from PyQt5.QtGui import QFont, QDoubleValidator, QIntValidator

if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(__file__)

ruta = os.path.join(base_path, "Archivos", "productos.json")

class EditarProducto(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Almacen de Productos")
        self.resize(400, 220)

        
        self.label_titulo = QLabel("Editar producto", self)
        self.label_titulo.setFont(QFont("Arial", 16))
        self.label_titulo.adjustSize()
        self.label_titulo.move((self.width() - self.label_titulo.width()) // 2, 0)
          
        self.label_id = QLabel("Dime el Id del producto: ", self)
        self.label_id.setFont(QFont("Arial", 12))
        self.label_id.adjustSize()
        self.label_id.move(30, 45)

        self.label_titulo1 = QLabel("Dime el nombre del producto: ", self)
        self.label_titulo1.setFont(QFont("Arial", 12))
        self.label_titulo1.adjustSize()
        self.label_titulo1.move(30, 75)

        self.label_titulo2 = QLabel("Dime el precio del producto: ", self)
        self.label_titulo2.setFont(QFont("Arial", 12))
        self.label_titulo2.adjustSize()
        self.label_titulo2.move(30, 105)

        self.label_titulo3 = QLabel("Dime la cantidad del producto: ", self)
        self.label_titulo3.setFont(QFont("Arial", 12))
        self.label_titulo3.adjustSize()
        self.label_titulo3.move(30, 135)

        self.texto_id = QLineEdit(self)
        self.texto_id.resize(100, 25)
        self.texto_id.move(250,40)
        self.texto_id.setFont(QFont("Arial", 10))

        self.texto1 = QLineEdit(self)
        self.texto1.resize(100, 25)
        self.texto1.move(250, 70)
        self.texto1.setFont(QFont("Arial", 10))

        self.texto2 = QLineEdit(self)
        self.texto2.resize(100, 25)
        self.texto2.move(250, 100)
        self.texto2.setFont(QFont("Arial", 10))

        self.texto3 = QLineEdit(self)
        self.texto3.resize(100, 25)
        self.texto3.move(250, 130)
        self.texto3.setFont(QFont("Arial", 10))


        val_precio = QDoubleValidator(0.0, 999999.99, 2, self)
        val_precio.setNotation(QDoubleValidator.StandardNotation)
        self.texto2.setValidator(val_precio)

        val_cantidad = QIntValidator(1, 999999, self)
        self.texto_id.setValidator(val_cantidad)
        self.texto3.setValidator(val_cantidad)


        self.label_error = QLabel("", self)
        self.label_error.setFont(QFont("Arial", 12))
        self.label_error.setGeometry(30, 155, 340, 25)
        self.label_error.setStyleSheet("color: red;")


        self.boton_aceptar = QPushButton("Aceptar", self)
        self.boton_salir = QPushButton("Salir", self)
        
        self.boton_aceptar.resize(70, 35)
        self.boton_salir.resize(70,35)
        
        espacio= 20
        ancho_total= espacio + self.boton_aceptar.width() + self.boton_salir.width()
        inicio_ancho = (self.width() - ancho_total)//2
        
        self.boton_aceptar.move(inicio_ancho, 180)
        self.boton_salir.move(inicio_ancho + espacio + self.boton_salir.width() ,180)
        
        self.boton_aceptar.clicked.connect(self.editar_opcion)
        self.boton_salir.clicked.connect(self.menu_supervisor)
        
        self.boton_aceptar.setFont(QFont("Arial", 12))
        self.boton_salir.setFont(QFont("Arial", 12))
        

        self.texto_id.returnPressed.connect(self.texto1.setFocus)
        self.texto1.returnPressed.connect(self.texto2.setFocus)
        self.texto2.returnPressed.connect(self.texto3.setFocus)
        self.texto3.returnPressed.connect(self.boton_aceptar.click)

    def editar_opcion(self):
        with open(ruta, "r", encoding="utf-8") as archivo:
             productos = json.load(archivo)

        n_id = self.texto_id.text().strip()
        n_nombre = self.texto1.text().strip()
        n_precio = self.texto2.text().strip()
        n_cantidad = self.texto3.text().strip()


        self.texto_id.setStyleSheet("")
        self.texto1.setStyleSheet("")
        self.texto2.setStyleSheet("")
        self.texto3.setStyleSheet("")
        self.label_error.setStyleSheet("color: red;")
        self.label_error.setText("")

        error = False

        if n_id == "":
            self.texto_id.setStyleSheet("border: 2px solid red;")
            error = True
            
        if n_nombre == "":
            self.texto1.setStyleSheet("border: 2px solid red;")
            error = True

        if n_precio == "" or not self.texto2.hasAcceptableInput():
            self.texto2.setStyleSheet("border: 2px solid red;")
            error = True

        if n_cantidad == "" or not self.texto3.hasAcceptableInput():
            self.texto3.setStyleSheet("border: 2px solid red;")
            error = True

        if error:
            self.label_error.setText("Dato erróneo: corrige los campos en rojo")
            return

        n_id = int(n_id)
        n_precio = float(n_precio)
        n_cantidad = int(n_cantidad)

    
        modificado= False
        for p in productos:
            if p["id"] == n_id:
                self.label_error.setStyleSheet("color: green;")
                self.label_error.setText("Producto editado correctamente")
                
                p["nombre"] = n_nombre
                p["precio"] = n_precio
                p["cantidad"] = n_cantidad
                modificado = True
        if modificado == False:
            self.label_error.setStyleSheet("color: red;")
            self.label_error.setText("No se encontro el producto")

        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(productos, archivo, indent=4, ensure_ascii=False)

        self.texto_id.clear()
        self.texto1.clear()
        self.texto2.clear()
        self.texto3.clear()
        
        self.texto_id.setFocus()

    
    def menu_supervisor(self):
        from Metodos.Menu_Supervisor import MenuSupervisor
        self.menu = MenuSupervisor()
        self.menu.show()
        self.close()

from PyQt5.QtWidgets import QWidget, QPushButton, QLabel, QLineEdit
from PyQt5.QtGui import QFont, QFontMetrics, QIntValidator
from Metodos.Agregar_producto import AgregarProducto
from Metodos.Editar_producto import EditarProducto
from Metodos.Eliminar_producto import EliminarProducto
from Metodos.Buscar_producto import BuscarProducto
from Metodos.Productos import Productos
from Metodos.Abrir_historial import AbrirHistorial

    
class MenuSupervisor(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Menu principal: ")
        self.adjustSize()
        self.resize(260, 250)
        
        self.label_titulo = QLabel("Menu principal: ", self)
        self.label_titulo.setFont(QFont("Arial",16))
        self.label_titulo.adjustSize()
        self.label_titulo.move(((self.width() - self.label_titulo.width() )//2), 0)
        
        self.label_opciones = QLabel("""
            (1) Agregar productos
            (2) Editar productos
            (3) Eliminar productos
            (4) Buscar producto
            (5) Lista de productos
            (6) Historial
            Inserta la opcion: 
            """, self)
        self.label_opciones.setFont(QFont("Arial",12))
        self.label_opciones.adjustSize()
        self.label_opciones.move(0, 15) 
        

        fuente = QFont("Arial", 12)
        metricas = QFontMetrics(fuente)
        ancho = metricas.horizontalAdvance("Inserte la opcion: ")

        self.cuadro_texto = QLineEdit(self)
        self.cuadro_texto.resize(40, 25)
        self.cuadro_texto.move( ancho + 50, 145)   
        self.cuadro_texto.setFont(QFont("Arial", 12))

        val_cantidad = QIntValidator(1, 9999999, self)
        self.cuadro_texto.setValidator(val_cantidad)

        self.label_error = QLabel("", self)
        self.label_error.setFont(QFont("Aria", 8))
        self.label_error.setGeometry(50, 165, 200, 30)
        self.label_error.setStyleSheet("Color: red")

        self.boton_aceptar = QPushButton("Aceptar", self)
        self.boton_salir = QPushButton("Salir", self)
        
        self.boton_aceptar.resize(70, 35)
        self.boton_salir.resize(70,35)
        
        espacio= 20
        ancho_total= espacio + self.boton_aceptar.width() + self.boton_salir.width()
        inicio_ancho = (self.width() - ancho_total)//2
        
        self.boton_aceptar.move(inicio_ancho, 200)
        self.boton_salir.move(inicio_ancho + espacio + self.boton_salir.width() ,200)
        
        self.boton_aceptar.clicked.connect(self.procesar_opcion)
        self.boton_salir.clicked.connect(self.pantalla_login)
        
        self.boton_aceptar.setFont(QFont("Arial", 12))
        self.boton_salir.setFont(QFont("Arial", 12))
        
        self.cuadro_texto.returnPressed.connect(self.boton_aceptar.click)
    

    def procesar_opcion(self):
        opcion = self.cuadro_texto.text().strip()

        self.cuadro_texto.setStyleSheet("")
        self.label_error.setStyleSheet("Color: red")
        self.label_error.setText("")
        
        error = False
        
        if opcion == "":
            self.cuadro_texto.setStyleSheet("border: 2px solid red")
            error = True
        
        if error:
            self.label_error.setText("Dato erroneo: \n" 
                                     "Corrige los campos de rojo")
            return
        
        
        opcion = int(opcion)
        
        if opcion == 1:
            self.agregar_producto()
        if opcion == 2:
            self.editar_producto()
        if opcion == 3:
            self.eliminar_producto()
        if opcion == 4:
            self.buscar_producto()
        if opcion == 5:
            self.productos()
        if opcion == 6:
            self.abrir_historial()
        else:
            self.label_error.setText("Dato erroneo: \n" 
                            "Corrige los campos de rojo")
            self.cuadro_texto.setStyleSheet("border: 2px solid red")
            return


    def agregar_producto(self):
        self.menu = AgregarProducto()
        self.menu.show()
        self.close()
        
    def editar_producto(self):
        self.menu= EditarProducto()
        self.menu.show()
        self.close()

    def eliminar_producto(self):
        self.menu = EliminarProducto()
        self.menu.show()
        self.close()

    def buscar_producto(self):
        self.menu = BuscarProducto()
        self.menu.show()
        self.close()

    def productos(self):
        self.menu = Productos()
        self.menu.show()
        self.close()
        
    def pantalla_login(self):
        from Main import PantallaLogin
        self.menu = PantallaLogin()
        self.menu.show()
        self.close()

    def abrir_historial(self):
        self.menu = AbrirHistorial()
        self.menu.show()
        self.close()
        
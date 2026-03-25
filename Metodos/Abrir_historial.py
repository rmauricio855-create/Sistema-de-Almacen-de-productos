from PyQt5.QtWidgets import QWidget, QPushButton, QLabel, QScrollArea, QVBoxLayout
from PyQt5.QtGui import QFont
import json, os, sys

if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(__file__)

ruta2 = os.path.join(base_path, "Archivos", "Historial_entradas_y_salidas.json")




class AbrirHistorial(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Almacen de Productos")
        self.resize(600, 400)

        self.label_titulo = QLabel("Lista de productos", self)
        self.label_titulo.setFont(QFont("Arial", 16))
        self.label_titulo.adjustSize()
        self.label_titulo.move((self.width() - self.label_titulo.width()) // 2, 10)


        self.boton_actualizar = QPushButton("Actualizar", self)
        self.boton_salir = QPushButton("Salir", self)
        
        self.boton_actualizar.resize(100, 35)
        self.boton_salir.resize(100,35)
        
        espacio= 20
        ancho_total= espacio + self.boton_actualizar.width() + self.boton_salir.width()
        inicio_ancho = (self.width() - ancho_total)//2
        
        self.boton_actualizar.move(inicio_ancho, 350)
        self.boton_salir.move(inicio_ancho + espacio + self.boton_salir.width() ,350)
        
        self.boton_actualizar.clicked.connect(self.abrir_historial)
        self.boton_salir.clicked.connect(self.menu_supervisor)
        
        self.boton_actualizar.setFont(QFont("Arial", 12))
        self.boton_salir.setFont(QFont("Arial", 12))
        
        self.scroll = QScrollArea(self)
        self.scroll.setGeometry(20, 50, 550, 260)
        self.scroll.setWidgetResizable(True)

        self.contenedor = QWidget()
        self.layout_contenedor = QVBoxLayout(self.contenedor)

        self.scroll.setWidget(self.contenedor)

        self.labels_productos = []

    def abrir_historial(self):
        with open(ruta2, "r", encoding="utf-8") as archivo2:
            productos = json.load(archivo2)
            
        while self.layout_contenedor.count():
            item = self.layout_contenedor.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        self.labels_productos.clear()

        for p in productos:
            label = QLabel(
                f"Id: {p['Id_producto']}   Nombre: {p['Producto']}   Movimiento: {p['Tipo']}   Cantidad: {p['Cantidad']} Fecha: {p['Fecha']} Hora: {p['Hora']}"
            )
            label.setFont(QFont("Arial", 12))
            self.layout_contenedor.addWidget(label)
            self.labels_productos.append(label)

    
    def menu_supervisor(self):
        from Metodos.Menu_Supervisor import MenuSupervisor
        self.menu = MenuSupervisor()
        self.menu.show()
        self.close()
import json, os, sys
from PyQt5.QtWidgets import QWidget, QPushButton, QLabel, QLineEdit, QRadioButton
from PyQt5.QtGui import QFont, QIntValidator
from datetime import datetime

if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(__file__)

ruta = os.path.join(base_path, "Archivos", "productos.json")

ruta2 = os.path.join(base_path, "Archivos", "Historial_entradas_y_salidas.json")

class EntradasSalidas(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Almacen de Productos")
        self.resize(450, 300)

        
        self.label_titulo = QLabel("Entradas y Salidas", self)
        self.label_titulo.setFont(QFont("Arial", 16))
        self.label_titulo.adjustSize()
        self.label_titulo.move((self.width() - self.label_titulo.width()) // 2, 0)
          
        self.label_id = QLabel("Dime el Id del producto que necesitas: ", self)
        self.label_id.setFont(QFont("Arial", 12))
        self.label_id.adjustSize()
        self.label_id.move(30, 40)
        
        self.label_cantidad = QLabel("Cantidad:", self)
        self.label_cantidad.setFont(QFont("Arial", 12))
        self.label_cantidad.adjustSize()
        self.label_cantidad.move(30, 180)
        
        self.label_entrada_salidad = QLabel("Selecione una opcion: ", self)
        self.label_entrada_salidad.setFont(QFont("Arial", 12))
        self.label_entrada_salidad.adjustSize()
        self.label_entrada_salidad.move(30, 150)
        
        self.label_error = QLabel("", self)
        self.label_error.setFont(QFont("Arial", 10))
        self.label_error.setGeometry(30, 57, 340, 25)
        self.label_error.setStyleSheet("color: red;")
        
        self.label_error2 = QLabel("", self)
        self.label_error2.setFont(QFont("Arial", 10))
        self.label_error2.setGeometry(30, 210, 340, 25)
        
        self.label_producto = QLabel("Nombre:\n"
                                        "Precio:\n"
                                        "Cantidad: ", self)
        self.label_producto.setFont(QFont("Arial", 12))
        self.label_producto.move(30, 85)


        self.texto_id = QLineEdit(self)
        self.texto_id.resize(50, 25)
        self.texto_id.move(300,35)
        self.texto_id.setFont(QFont("Arial", 10))
        
        self.texto_cantidad = QLineEdit(self)
        self.texto_cantidad.resize(50,25)
        self.texto_cantidad.move(30+self.label_cantidad.width(), 175)
        self.texto_cantidad.setFont(QFont("Arial",12))


        val_cantidad = QIntValidator(1, 999999, self)
        self.texto_id.setValidator(val_cantidad)
        self.texto_cantidad.setValidator(val_cantidad)


        self.boton_buscar = QPushButton("Buscar", self)       
        self.boton_buscar.resize(70, 27)
        self.boton_buscar.move(349, 34)
        self.boton_buscar.clicked.connect(self.buscar_opcion)
        self.boton_buscar.setFont(QFont("Arial", 12))


        self.boton_aceptar = QPushButton("Aceptar", self)
        self.boton_salir = QPushButton("Salir", self)
              
        self.boton_aceptar.resize(70, 35)
        self.boton_salir.resize(70,35)
        
        espacio= 10
        ancho_total= espacio + self.boton_aceptar.width() + self.boton_salir.width()
        inicio_ancho = 280
        
        self.boton_aceptar.move(inicio_ancho, 250)
        self.boton_salir.move(inicio_ancho + espacio + self.boton_salir.width() ,250)
        
        self.boton_aceptar.setFont(QFont("Arial", 12))
        self.boton_salir.setFont(QFont("Arial", 12))
        
        self.entrada = QRadioButton("Entrada", self)
        self.entrada.move(30+ self.label_entrada_salidad.width(),150)
        self.entrada.setFont(QFont("Arial", 12))
        
        self.salida = QRadioButton("Salida", self)
        self.salida.move(125 + self.label_entrada_salidad.width(),150)
        self.salida.setFont(QFont("Arial", 12))
        
        self.boton_aceptar.clicked.connect(self.buscar_opcion)
        self.boton_aceptar.clicked.connect(self.entrada_salidad)
        self.boton_salir.clicked.connect(self.main)

        
        self.texto_id.returnPressed.connect(self.boton_buscar.click)
        self.boton_buscar.clicked.connect(self.entrada.click)
        self.entrada.clicked.connect(self.texto_cantidad.setFocus)
        self.texto_cantidad.returnPressed.connect(self.boton_aceptar.click)
        
        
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
        
        
        
    def entrada_salidad(self):
        with open(ruta, "r", encoding="utf-8") as archivo:
            productos = json.load(archivo)
            
        cantidad = self.texto_cantidad.text().strip()
        n_id = self.texto_id.text().strip()
        
        self.texto_cantidad.setStyleSheet("")
        self.label_error.setStyleSheet("color: red;")
        self.label_error.setText("")

        error = False

        if cantidad == "":
            self.texto_cantidad.setStyleSheet("border: 2px solid red;")
            error = True
            
        if n_id == "":
            self.texto_id.setStyleSheet("border: 2px solid red;")
            error = True

        if error:
            self.label_error.setText("Dato erróneo: corrige los campos en rojo")
            return
        
        cantidad = int(cantidad)
        n_id = int(n_id)

        movimiento = {}
        ahora = datetime.now()
        fecha = ahora.strftime("%Y-%m-%d")
        hora = ahora.strftime("%H:%M:%S")

        for p in productos:
            if p["id"] == n_id:
                if self.entrada.isChecked():
                        p["cantidad"] += cantidad
                        self.label_error2.setStyleSheet("color: green;")
                        self.label_error2.setText("Modificacion Exitosa")
                        self.texto_cantidad.clear()
                        self.buscar_opcion()
                        
                        movimiento = {
                            "Id_producto": n_id,
                            "Producto": p["nombre"],
                            "Tipo": "Entrada",
                            "Cantidad": cantidad,
                            "Fecha": fecha,
                            "Hora": hora
                        }
                
                elif self.salida.isChecked():
                    if p["cantidad"] >= cantidad:
                            p["cantidad"] -= cantidad
                            self.label_error2.setStyleSheet("color: green;")
                            self.label_error2.setText("Modificacion Exitosa")
                            self.texto_cantidad.clear()
                            self.buscar_opcion()
                            
                            movimiento = {
                                "Id_producto": n_id,
                                "Producto": p["nombre"],
                                "Tipo": "Salida",
                                "Cantidad": cantidad,
                                "Fecha": fecha,
                                "Hora": hora
                            }
                    else: 
                        self.label_error2.setStyleSheet("color: red;")
                        self.label_error2.setText("Cantidad insuficiente")
                
                else: 
                    self.label_error2.setStyleSheet("color: red;")
                    self.label_error2.setText("No se pudo hacerla operacion")
            else: 
                continue
                    
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(productos, archivo, indent=4, ensure_ascii=False)
                

        #GUARDAR EL HISTORIAL
        if os.path.exists(ruta2):
            try:
                with open(ruta2, "r", encoding="utf-8") as archivo2:
                    historial = json.load(archivo2)
            except json.JSONDecodeError:
                historial = []
        else:
            historial = []
        
        if movimiento:
            historial.append(movimiento)
        
        with open(ruta2, "w", encoding="utf-8") as archivo2:
            json.dump(historial, archivo2, indent=4, ensure_ascii=False)
        
        
    def main(self):
        from Main import PantallaLogin
        self.menu = PantallaLogin()
        self.menu.show()
        self.close()
                
    
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel
from PyQt5.QtGui import QFont
from Metodos.Menu_Supervisor import MenuSupervisor
from Metodos.Entradas_y_salidas import EntradasSalidas


class PantallaLogin(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Almacen de Productos")
        self.resize(300, 100)
        
        self.label = QLabel("Ingrese su usario: ", self)
        self.label.setFont(QFont("Arial",16))
        self.label.adjustSize()
        self.label.move(((self.width() - self.label.width() )//2), 0)
        
        self.boton_supervisor = QPushButton("Supervisor", self)
        self.boton_empleado = QPushButton("Empleado", self)
        
        self.boton_supervisor.resize(100,30)
        self.boton_empleado.resize(100,30)      
        
        espacio= 20
        ancho_total= espacio + self.boton_empleado.width() + self.boton_supervisor.width()
        inicio_ancho = (self.width() - ancho_total)//2
        
        self.boton_supervisor.move(inicio_ancho, 30)
        self.boton_empleado.move(inicio_ancho + espacio + self.boton_empleado.width(), 30)
        
        self.boton_supervisor.clicked.connect(self.menu_supervisor)
        self.boton_empleado.clicked.connect(self.entradas_salidas)
        
    def menu_supervisor(self):
        self.menu = MenuSupervisor()
        self.menu.show()
        self.close()
        
    def entradas_salidas(self):
        self.menu = EntradasSalidas()
        self.menu.show()
        self.close()
        
       

def main():
    app = QApplication(sys.argv)
    window = PantallaLogin()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
    
        
    
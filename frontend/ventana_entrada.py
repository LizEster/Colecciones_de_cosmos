from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, 
                             QPushButton, QHBoxLayout)
from PyQt5.QtCore import Qt, pyqtSignal
from frontend.ventana_principal import VentanaPrincipal

class VentanaEntrada(QWidget):
    senal_ingresar = pyqtSignal()

    def __init__(self,*args,**kwaargs) -> None:
        super().__init__(*args,**kwaargs)
        self.ventana_principal = None
        self.init_gui()
        
    def init_gui(self):
        self.setWindowTitle('Departamento de las Colecciones del Cosmos')
        self.setGeometry(600, 200, 400, 300)
        layout_principal = QVBoxLayout()
        self.label_bienvenida = QLabel(
            '  Bienvenid@ al\n'
            ' Departamento de las\n'
            'Colecciones del Cosmos'
        )
        self.label_bienvenida.move(200,100)
        self.boton_ingreso = QPushButton('Botón de\nIngreso')
        self.boton_ingreso.resize(self.boton_ingreso.sizeHint())
        self.boton_ingreso.clicked.connect(self.abrir_ventana_principal)
        layout_boton = QHBoxLayout()
        layout_boton.addStretch()
        layout_boton.addWidget(self.boton_ingreso)
        layout_boton.addStretch()
        layout_principal.addWidget(self.label_bienvenida)
        layout_principal.addLayout(layout_boton)
        layout_principal.addStretch()
        self.setLayout(layout_principal)
    
    def abrir_ventana_principal(self):
        self.ventana_principal = VentanaPrincipal()
        self.ventana_principal.show()
        self.senal_ingresar.emit()
        self.close()
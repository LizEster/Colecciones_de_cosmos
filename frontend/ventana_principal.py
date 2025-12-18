from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QPushButton, 
                             QHBoxLayout, QLineEdit, QTextEdit, QFileDialog,
                             QMessageBox)
from PyQt5.QtCore import Qt
from frontend.ventana_mapa import VentanaMapa
from backend.filtrar_consultas import filtrar

class VentanaPrincipal(QWidget):
    
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.path_archivo = None
        self.ventana_mapa = None
        self.init_gui()
        
    def init_gui(self):
        self.setWindowTitle('Departamento de las Colecciones del Cosmos')
        self.setGeometry(600, 200, 700, 600)
        layout_principal = QVBoxLayout()
        layout_superior = QHBoxLayout()

        self.boton_path = QPushButton('path base de datos\n(QFileDialog)')
        self.boton_path.setMaximumWidth(160)
        self.boton_path.setMaximumHeight(80)
        self.boton_path.clicked.connect(self.seleccionar_archivo)
        

        self.input_consulta = QLineEdit()
        self.input_consulta.setPlaceholderText('Ejemplo: Astronauta o Mineral,id_mineral=1')
        self.input_consulta.setMaximumHeight(40)
        

        self.boton_ejec = QPushButton('consulta')
        self.boton_ejec.setMaximumWidth(110)
        self.boton_ejec.setMaximumHeight(60)
        self.boton_ejec.clicked.connect(self.consulta)
        
        layout_superior.addWidget(self.boton_path)
        layout_superior.addWidget(self.input_consulta)
        layout_superior.addWidget(self.boton_ejec)
        

        self.label_resultado = QLabel('Resultado de consulta\n(scroll)')
        
        self.area_resultados = QTextEdit()
        self.area_resultados.setReadOnly(True)
        self.area_resultados.setPlaceholderText('Los resultados aqui...')
        

        layout_inferior = QHBoxLayout()
        layout_inferior.addStretch()
        self.boton_mapa = QPushButton('Boton de mapa')
        self.boton_mapa.setMaximumWidth(120)
        self.boton_mapa.setMaximumHeight(60)
        self.boton_mapa.clicked.connect(self.abrir_mapa)
        layout_inferior.addWidget(self.boton_mapa)
        
        layout_principal.addLayout(layout_superior)
        layout_principal.addWidget(self.label_resultado)
        layout_principal.addWidget(self.area_resultados)
        layout_principal.addLayout(layout_inferior)
        
        self.setLayout(layout_principal)
    
    def seleccionar_archivo(self):
        archivo, _ = QFileDialog.getOpenFileName(
            self,
            'Seleccionar archivos',
            'data',
            'Archivos CSV (*.csv);;Todos los archivos (*.*)')
        if archivo:
            self.path_archivo = archivo
            QMessageBox.information(self, 'Archivo seleccionado', f'Archivo cargado:\n{archivo}')
    
    def consulta(self):
        consulta = self.input_consulta.text().strip()
        if not consulta:
            QMessageBox.warning(self, 'Error', 'Ingrese una consulta')
            return
        
        try:
            resultados = filtrar(self.path_archivo, consulta)
            if resultados:
                texto = ''
                for i in resultados:
                    texto += f'{i}\n'
                self.area_resultados.setText(texto)
            else:
                self.area_resultados.setText('No hay resultados.')
        except FileNotFoundError:
            QMessageBox.critical(self, 'Error', f'No se encontro:\n{self.path_archivo}')
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Error al procesar:\n{str(e)}')
    
    def abrir_mapa(self):
        self.ventana_mapa = VentanaMapa(self.path_archivo)
        self.ventana_mapa.show()
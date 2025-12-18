import os
from PyQt5.QtWidgets import QWidget, QLabel, QMessageBox
from PyQt5.QtGui import QPixmap
from parametros import DIM_MAPA,X1,Y1,X2,Y2,CANTIDAD_P,F_RADIO
from backend.procesar_datos import procesar_planeta
from utilidades import radio_planeta


class VentanaMapa(QWidget):
    def __init__(self, path_archivo_planetas, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.path_archivo = path_archivo_planetas
        self.init_gui()
        
    def init_gui(self):
        ancho, alto = DIM_MAPA
        self.setMaximumSize(ancho, alto)
        self.setMinimumSize(ancho, alto)
        self.setGeometry(400, 200, ancho, alto)
        self.setWindowTitle('Mapa Galactico')
        try:
            planetas_ver = procesar_planeta(self.path_archivo, X1, Y1, X2, Y2, CANTIDAD_P)
            self.ver_planetas(planetas_ver) 
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Error al cargar el mapa:\n{str(e)}')
            self.close()

    def ver_planetas(self, planetas):
        lugar_x = X2 - X1
        lugar_y = Y2 - Y1
        ancho, alto = DIM_MAPA
        for planeta in planetas:
            label_planeta = QLabel(self)
            ruta = self.sprite(planeta.tipo)
            pix = QPixmap(ruta)
            radio = radio_planeta(planeta.id_planeta, planeta.tamano)
            tamaño = int(radio * F_RADIO)
            x_pos = (planeta.coordenada_x - X1) / lugar_x
            y_pos = (planeta.coordenada_y - Y1) / lugar_y
            x_definitiva = x_pos * ancho
            y_definitiva = y_pos * alto
            x = int(x_definitiva - (tamaño / 2))
            y = int(y_definitiva - (tamaño / 2))
            label_planeta.setGeometry(x, y, tamaño, tamaño)
            label_planeta.setPixmap(pix)
            label_planeta.setScaledContents(True)
            label_planeta.show()
    def sprite(self, tipo):
        nombre = tipo.lower()
        nombre = nombre.replace('í', 'i')
        nombre = nombre.replace('é', 'e')
        nombre = nombre.replace('ó', 'o')
        nombre_archivo = nombre + ".png"
        return os.path.join("frontend", "sprites", nombre_archivo)
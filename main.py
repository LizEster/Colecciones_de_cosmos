import sys
from PyQt5.QtWidgets import QApplication
from frontend.ventana_entrada import VentanaEntrada


def main():
    app = QApplication(sys.argv)
    ventana_entrada = VentanaEntrada()
    ventana_entrada.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
from PyQt5 import QtWidgets, uic
from pathlib import Path
from load.load_ventana_calculadora import VentanaCalculadora

BASE_DIR = Path(__file__).resolve().parent.parent

class MenuPrincipal (QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        # Carga la interfaz creada en Qt Designer.
        uic.loadUi(BASE_DIR / "gui" / "menu_principal.ui", self)
        self.showMaximized()
        
        self.actionCalculadora.triggered.connect(self.ingresarCalculadora)
        self.actionSalir.triggered.connect(self.salir)
      
        
    def ingresarCalculadora(self):
        vc = VentanaCalculadora()
        vc.exec()
        
    def salir(self):
        self.close()

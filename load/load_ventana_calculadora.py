from PyQt5 import QtWidgets, uic
from pathlib import Path
from clases.calculadora import Calculadora

BASE_DIR = Path(__file__).resolve().parent.parent


class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        # Carga la interfaz creada en Qt Designer.
        uic.loadUi(BASE_DIR / "gui" / "ventana_calculadora.ui", self)
        self.show()
        
        self.boton_sumar.clicked.connect(self.botonSumarClick)
        
        
    def botonSumarClick(self):
        try:
            num1 = int(self.edit_numero1.text())
            num2 = int(self.edit_numero2.text())
        except ValueError:
            QtWidgets.QMessageBox.warning(
                self,
                "Dato invalido",
                "Escribe numeros enteros en ambos campos."
            )
            return

        cal = Calculadora(num1, num2)
        cal.calcularSuma()
        self.label_resultado.setText(str(cal.resultado))

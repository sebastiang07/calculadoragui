import os
import sys 
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PYTHON_VERSION = f"python{sys.version_info.major}.{sys.version_info.minor}"

for env_name in ("venv", ".venv"):
    qt_plugins_dir = BASE_DIR / env_name / "lib" / PYTHON_VERSION / "site-packages" / "PyQt5" / "Qt5" / "plugins"
    if qt_plugins_dir.exists():
        os.environ.setdefault("QT_PLUGIN_PATH", str(qt_plugins_dir))
        os.environ.setdefault("QT_QPA_PLATFORM_PLUGIN_PATH", str(qt_plugins_dir / "platforms"))
        break

from PyQt5 import QtWidgets
from load.load_ventana_calculadora import VentanaCalculadora

def main():
    app = QtWidgets.QApplication(sys.argv)
    ventana = VentanaCalculadora()
    sys.exit(app.exec())
    
if __name__ == "__main__":
    main()

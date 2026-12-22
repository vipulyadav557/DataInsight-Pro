import logging
import sys
from config import LOG_DIR
from PySide6.QtWidgets import QApplication
from app.main_window import MainWindow
from app.styles import apply_theme

def main():
    logging.basicConfig(
        filename=LOG_DIR / "app.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    app = QApplication(sys.argv)
    app.setApplicationName("DataInsight Pro")
    apply_theme(app, "dark")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()

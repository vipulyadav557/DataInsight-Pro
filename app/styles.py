from PySide6.QtGui import QFont

DARK = '''
QWidget { background: #111827; color: #e5e7eb; font-family: "Segoe UI"; font-size: 10pt; }
QMainWindow { background: #0b1220; }
QFrame#Sidebar { background: #0f172a; border-right: 1px solid #263244; }
QLabel#Brand { color: #f8fafc; font-size: 18pt; font-weight: 700; padding: 12px; }
QPushButton { background: #1f2937; color: #e5e7eb; border: 1px solid #334155; border-radius: 7px; padding: 8px 12px; }
QPushButton:hover { background: #334155; }
QPushButton:checked { background: #2563eb; border-color: #60a5fa; }
QPushButton#Primary { background: #2563eb; border: 0; font-weight: 600; }
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QTextEdit, QTableWidget { background: #0b1220; color: #e5e7eb; border: 1px solid #334155; border-radius: 5px; padding: 6px; }
QHeaderView::section { background: #1e293b; color: #e2e8f0; padding: 6px; border: 0; }
QTabWidget::pane { border: 1px solid #334155; }
QScrollArea { border: 0; }
QLabel#PageTitle { font-size: 20pt; font-weight: 700; color: #f8fafc; }
QLabel#Muted { color: #94a3b8; }
'''
LIGHT = '''
QWidget { background: #f8fafc; color: #172033; font-family: "Segoe UI"; font-size: 10pt; }
QMainWindow { background: #eef2f7; }
QFrame#Sidebar { background: #ffffff; border-right: 1px solid #dbe2ea; }
QLabel#Brand { color: #172033; font-size: 18pt; font-weight: 700; padding: 12px; }
QPushButton { background: #ffffff; color: #172033; border: 1px solid #cbd5e1; border-radius: 7px; padding: 8px 12px; }
QPushButton:hover { background: #e2e8f0; }
QPushButton:checked { background: #dbeafe; border-color: #2563eb; }
QPushButton#Primary { background: #2563eb; color: white; border: 0; font-weight: 600; }
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QTextEdit, QTableWidget { background: white; color: #172033; border: 1px solid #cbd5e1; border-radius: 5px; padding: 6px; }
QHeaderView::section { background: #e2e8f0; color: #172033; padding: 6px; border: 0; }
QLabel#PageTitle { font-size: 20pt; font-weight: 700; color: #0f172a; }
QLabel#Muted { color: #64748b; }
'''
def apply_theme(app, theme):
    app.setStyleSheet(DARK if theme == "dark" else LIGHT)
    app.setFont(QFont("Segoe UI", 10))

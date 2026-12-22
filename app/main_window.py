import logging
from pathlib import Path
import pandas as pd
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel,
    QPushButton, QStackedWidget, QFileDialog, QMessageBox, QStatusBar)
from app.styles import apply_theme
from database.db import init_db, save_dataset
from pages.dashboard_page import DashboardPage
from pages.data_page import DataPage
from pages.analysis_page import AnalysisPage
from pages.cleaning_page import CleaningPage
from pages.visualization_page import VisualizationPage
from pages.database_page import DatabasePage
from pages.reports_page import ReportsPage
from modules.data_loader import load_dataset
from config import APP_NAME

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        init_db()
        self.df = None
        self.original_df = None
        self.dataset_name = "No dataset loaded"
        self.chart_paths = []
        self.theme = "dark"
        self.setWindowTitle(APP_NAME)
        self.resize(1380, 860)
        self.setMinimumSize(1050, 680)
        root = QWidget()
        layout = QHBoxLayout(root); layout.setContentsMargins(0,0,0,0); layout.setSpacing(0)
        sidebar = QFrame(); sidebar.setObjectName("Sidebar"); sidebar.setFixedWidth(220)
        side = QVBoxLayout(sidebar); side.setContentsMargins(12,16,12,12)
        brand = QLabel("◈ DataInsight"); brand.setObjectName("Brand"); side.addWidget(brand)
        side.addWidget(QLabel("WORKSPACE"))
        self.stack = QStackedWidget()
        self.pages = [
            DashboardPage(self), DataPage(self), AnalysisPage(self), CleaningPage(self),
            VisualizationPage(self), DatabasePage(self), ReportsPage(self)
        ]
        names = ["Dashboard", "Import & Explore", "EDA Analysis", "Data Cleaning", "Visualization", "SQL Database", "Reports"]
        self.nav_buttons = []
        for i, name in enumerate(names):
            b = QPushButton(name); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda checked=False, index=i: self.navigate(index))
            side.addWidget(b); self.nav_buttons.append(b); self.stack.addWidget(self.pages[i])
        side.addStretch(1)
        open_btn = QPushButton("＋  Import Dataset"); open_btn.setObjectName("Primary")
        open_btn.clicked.connect(self.open_dataset); side.addWidget(open_btn)
        theme_btn = QPushButton("Toggle Light / Dark")
        theme_btn.clicked.connect(self.toggle_theme); side.addWidget(theme_btn)
        side.addWidget(QLabel("DataInsight Pro  •  v1.0"))
        layout.addWidget(sidebar); layout.addWidget(self.stack, 1)
        self.setCentralWidget(root)
        self.setStatusBar(QStatusBar())
        self.statusBar().showMessage("Ready • Import a dataset to begin")
        self.navigate(0)

    def navigate(self, index):
        self.stack.setCurrentIndex(index)
        for i, b in enumerate(self.nav_buttons): b.setChecked(i == index)
        self.pages[index].refresh()

    def open_dataset(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open dataset", "", "Data files (*.csv *.xlsx *.xls *.json)")
        if not path: return
        try:
            df = load_dataset(path)
            if df.shape[1] == 0: raise ValueError("The selected file has no columns.")
            self.df = df.copy()
            self.original_df = df.copy()
            self.dataset_name = Path(path).name
            save_dataset(self.dataset_name, path, len(df), len(df.columns))
            self.statusBar().showMessage(f"Loaded {self.dataset_name} • {len(df):,} rows × {len(df.columns)} columns")
            self.refresh_all()
            QMessageBox.information(self, "Dataset loaded", f"Loaded {self.dataset_name}\n{len(df):,} rows × {len(df.columns)} columns")
        except Exception as exc:
            logging.exception("Dataset import failed")
            QMessageBox.critical(self, "Import failed", str(exc))

    def refresh_all(self):
        for page in self.pages: page.refresh()

    def require_data(self):
        if self.df is None:
            QMessageBox.information(self, "No dataset", "Import a CSV, Excel or JSON dataset first.")
            return False
        return True

    def toggle_theme(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        apply_theme(self, self.theme)

from PySide6.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QTableWidget,QTableWidgetItem,QLineEdit,QFileDialog,QMessageBox
from PySide6.QtCore import Qt
from modules.data_loader import load_dataset
from database.db import save_dataset
from pathlib import Path

class DataPage(QWidget):
    def __init__(self, window):
        super().__init__(); self.window=window
        lay=QVBoxLayout(self); lay.setContentsMargins(28,24,28,24)
        title=QLabel("Import & Explore"); title.setObjectName("PageTitle"); lay.addWidget(title)
        row=QHBoxLayout(); self.search=QLineEdit(); self.search.setPlaceholderText("Search visible rows...")
        self.search.textChanged.connect(self.populate); row.addWidget(self.search)
        b=QPushButton("Open dataset"); b.setObjectName("Primary"); b.clicked.connect(window.open_dataset); row.addWidget(b)
        export=QPushButton("Export CSV"); export.clicked.connect(self.export_csv); row.addWidget(export)
        lay.addLayout(row)
        self.meta=QLabel("No dataset loaded"); self.meta.setObjectName("Muted"); lay.addWidget(self.meta)
        self.table=QTableWidget(); self.table.setSortingEnabled(True); lay.addWidget(self.table)
    def refresh(self):
        df=self.window.df
        if df is None:
            self.meta.setText("No dataset loaded"); self.table.clear(); self.table.setRowCount(0); self.table.setColumnCount(0); return
        self.meta.setText(f"{self.window.dataset_name}  •  {len(df):,} rows × {len(df.columns)} columns  •  Showing first 1,000 rows")
        self.populate()
    def populate(self):
        df=self.window.df
        if df is None:return
        view=df.head(1000)
        q=self.search.text().strip().lower()
        if q:
            mask=view.astype(str).apply(lambda col: col.str.lower().str.contains(q,na=False)).any(axis=1)
            view=view[mask]
        self.table.setSortingEnabled(False); self.table.clear()
        self.table.setColumnCount(len(view.columns)); self.table.setHorizontalHeaderLabels([str(c) for c in view.columns])
        self.table.setRowCount(len(view))
        for r,(_,record) in enumerate(view.iterrows()):
            for c,val in enumerate(record):
                self.table.setItem(r,c,QTableWidgetItem("" if str(val)=="nan" else str(val)))
        self.table.resizeColumnsToContents(); self.table.setSortingEnabled(True)
    def export_csv(self):
        if not self.window.require_data():return
        path,_=QFileDialog.getSaveFileName(self,"Export CSV","cleaned_dataset.csv","CSV (*.csv)")
        if path:
            try:self.window.df.to_csv(path,index=False); QMessageBox.information(self,"Exported",f"Saved to {path}")
            except Exception as e:QMessageBox.critical(self,"Export failed",str(e))

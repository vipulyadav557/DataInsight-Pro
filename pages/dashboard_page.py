from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QPushButton, QGridLayout
from modules.data_analysis import dataset_summary
from database.db import list_datasets, list_analysis

class DashboardPage(QWidget):
    def __init__(self, window):
        super().__init__(); self.window = window
        self.layout = QVBoxLayout(self); self.layout.setContentsMargins(28,24,28,24)
        title = QLabel("Dashboard"); title.setObjectName("PageTitle"); self.layout.addWidget(title)
        sub = QLabel("Your data workspace at a glance"); sub.setObjectName("Muted"); self.layout.addWidget(sub)
        self.cards = QGridLayout(); self.layout.addLayout(self.cards)
        self.info = QLabel("Import a dataset to see your analytics overview.")
        self.layout.addWidget(self.info)
        self.recent = QLabel("Recent datasets and analysis history appear here.")
        self.layout.addWidget(self.recent)
        self.layout.addStretch(1)
        self.refresh()
    def refresh(self):
        while self.cards.count():
            item = self.cards.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        values = {"Rows": "—", "Columns": "—", "Missing values": "—", "Duplicates": "—"}
        if self.window.df is not None:
            s = dataset_summary(self.window.df)
            values = {"Rows": f"{s['rows']:,}", "Columns": str(s["columns"]), "Missing values": f"{s['missing']:,}", "Duplicates": f"{s['duplicates']:,}"}
        for i,(k,v) in enumerate(values.items()):
            box = QFrame(); box.setFrameShape(QFrame.StyledPanel)
            lay = QVBoxLayout(box); l=QLabel(k); l.setObjectName("Muted"); n=QLabel(v); n.setStyleSheet("font-size:24pt;font-weight:700;")
            lay.addWidget(l); lay.addWidget(n); self.cards.addWidget(box,0,i)
        if self.window.df is not None:
            self.info.setText(f"Active dataset: {self.window.dataset_name}  |  {self.window.df.shape[0]:,} records  |  {self.window.df.shape[1]} fields")
        else: self.info.setText("No dataset loaded. Use Import Dataset to begin.")
        ds = list_datasets()[:5]
        self.recent.setText("Recent imports:\n" + ("\n".join(f"• {r['name']} — {r['rows_count']} rows" for r in ds) if ds else "No imports saved yet."))

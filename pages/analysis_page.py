from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QPushButton,QTableWidget,QTableWidgetItem,QHBoxLayout,QMessageBox
from modules.data_analysis import descriptive_statistics,missing_summary,correlation_matrix
from database.db import save_analysis

class AnalysisPage(QWidget):
    def __init__(self,window):
        super().__init__();self.window=window
        lay=QVBoxLayout(self);lay.setContentsMargins(28,24,28,24)
        title=QLabel("Exploratory Data Analysis");title.setObjectName("PageTitle");lay.addWidget(title)
        row=QHBoxLayout()
        for label,fn in [("Descriptive statistics",self.stats),("Missing values",self.missing),("Correlation matrix",self.corr)]:
            b=QPushButton(label);b.clicked.connect(fn);row.addWidget(b)
        lay.addLayout(row)
        self.note=QLabel("Choose an analysis to inspect your active dataset.");self.note.setObjectName("Muted");lay.addWidget(self.note)
        self.table=QTableWidget();lay.addWidget(self.table)
    def refresh(self): pass
    def show_df(self,df):
        self.table.clear();self.table.setRowCount(len(df));self.table.setColumnCount(len(df.columns))
        self.table.setHorizontalHeaderLabels([str(x) for x in df.columns]);self.table.setVerticalHeaderLabels([str(x) for x in df.index])
        for r in range(len(df)):
            for c in range(len(df.columns)):
                self.table.setItem(r,c,QTableWidgetItem(str(df.iloc[r,c])))
        self.table.resizeColumnsToContents()
    def run(self,kind,fn):
        if not self.window.require_data():return
        try:
            result=fn(self.window.df);self.show_df(result)
            self.note.setText(f"{kind} • {len(result)} rows")
            save_analysis(self.window.dataset_name,kind,f"{len(result)} output rows")
        except Exception as e:QMessageBox.warning(self,"Analysis",str(e))
    def stats(self):self.run("Descriptive statistics",descriptive_statistics)
    def missing(self):self.run("Missing values",missing_summary)
    def corr(self):self.run("Correlation matrix",correlation_matrix)

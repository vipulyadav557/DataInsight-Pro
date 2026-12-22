from PySide6.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,QTextEdit,QTableWidget,QTableWidgetItem,QMessageBox
from database.db import table_names,table_preview,run_read_query,save_dataframe

class DatabasePage(QWidget):
    def __init__(self,window):
        super().__init__();self.window=window
        lay=QVBoxLayout(self);lay.setContentsMargins(28,24,28,24)
        title=QLabel("SQL Database");title.setObjectName("PageTitle");lay.addWidget(title)
        row=QHBoxLayout();self.tables=QComboBox();row.addWidget(self.tables)
        refresh=QPushButton("Refresh tables");refresh.clicked.connect(self.refresh);row.addWidget(refresh)
        view=QPushButton("Preview table");view.clicked.connect(self.preview);row.addWidget(view)
        save=QPushButton("Save active dataset as SQL table");save.clicked.connect(self.save_active);row.addWidget(save);lay.addLayout(row)
        self.query=QTextEdit();self.query.setPlaceholderText("SELECT name, rows_count FROM datasets;");self.query.setFixedHeight(95);lay.addWidget(self.query)
        run=QPushButton("Run read-only SQL query");run.setObjectName("Primary");run.clicked.connect(self.run_query);lay.addWidget(run)
        self.result=QTableWidget();lay.addWidget(self.result,1)
    def refresh(self):
        self.tables.clear();self.tables.addItems(table_names())
    def show_result(self,cols,rows):
        self.result.clear();self.result.setColumnCount(len(cols));self.result.setRowCount(len(rows));self.result.setHorizontalHeaderLabels([str(c) for c in cols])
        for r,row in enumerate(rows):
            for c,val in enumerate(row):self.result.setItem(r,c,QTableWidgetItem(str(val)))
        self.result.resizeColumnsToContents()
    def preview(self):
        try:
            if self.tables.currentText():self.show_result(*table_preview(self.tables.currentText()))
        except Exception as e:QMessageBox.warning(self,"SQL",str(e))
    def run_query(self):
        try:self.show_result(*run_read_query(self.query.toPlainText()))
        except Exception as e:QMessageBox.warning(self,"SQL query",str(e))
    def save_active(self):
        if not self.window.require_data():return
        try:
            name=save_dataframe(self.window.df,self.window.dataset_name.rsplit(".",1)[0]);self.refresh()
            self.tables.setCurrentText(name);QMessageBox.information(self,"Saved",f"Dataset saved as SQL table: {name}")
        except Exception as e:QMessageBox.critical(self,"Database error",str(e))

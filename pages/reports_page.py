from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QPushButton,QHBoxLayout,QFileDialog,QMessageBox
from modules.report_generator import generate_pdf_report
from config import EXPORT_DIR

class ReportsPage(QWidget):
    def __init__(self,window):
        super().__init__();self.window=window
        lay=QVBoxLayout(self);lay.setContentsMargins(28,24,28,24)
        title=QLabel("Reports & Export");title.setObjectName("PageTitle");lay.addWidget(title)
        lay.addWidget(QLabel("Export the active dataset or generate a PDF report with summary statistics and saved charts."))
        row=QHBoxLayout()
        for label,fn in [("Export CSV",self.csv),("Export Excel",self.excel),("Generate PDF report",self.pdf)]:
            b=QPushButton(label);b.setObjectName("Primary" if "PDF" in label else "");b.clicked.connect(fn);row.addWidget(b)
        lay.addLayout(row);lay.addStretch()
    def csv(self):
        if not self.window.require_data():return
        path,_=QFileDialog.getSaveFileName(self,"Export CSV",str(EXPORT_DIR/"dataset.csv"),"CSV (*.csv)")
        if path:
            try:self.window.df.to_csv(path,index=False);QMessageBox.information(self,"Exported",path)
            except Exception as e:QMessageBox.critical(self,"Export",str(e))
    def excel(self):
        if not self.window.require_data():return
        path,_=QFileDialog.getSaveFileName(self,"Export Excel",str(EXPORT_DIR/"dataset.xlsx"),"Excel (*.xlsx)")
        if path:
            try:self.window.df.to_excel(path,index=False);QMessageBox.information(self,"Exported",path)
            except Exception as e:QMessageBox.critical(self,"Export",str(e))
    def pdf(self):
        if not self.window.require_data():return
        path,_=QFileDialog.getSaveFileName(self,"Generate PDF",str(EXPORT_DIR/"analysis_report.pdf"),"PDF (*.pdf)")
        if path:
            try:generate_pdf_report(self.window.df,path,self.window.dataset_name,self.window.chart_paths);QMessageBox.information(self,"Report generated",path)
            except Exception as e:QMessageBox.critical(self,"Report",str(e))

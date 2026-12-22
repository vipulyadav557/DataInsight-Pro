from pathlib import Path
from PySide6.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,QLineEdit,QMessageBox,QFileDialog
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from modules.visualization import create_chart,save_chart
from config import EXPORT_DIR

class VisualizationPage(QWidget):
    def __init__(self,window):
        super().__init__();self.window=window;self.fig=None
        lay=QVBoxLayout(self);lay.setContentsMargins(28,24,28,24)
        title=QLabel("Data Visualization");title.setObjectName("PageTitle");lay.addWidget(title)
        row=QHBoxLayout();self.kind=QComboBox();self.kind.addItems(["bar","line","scatter","box","histogram","pie","heatmap"])
        self.x=QComboBox();self.y=QComboBox();self.chart_title=QLineEdit();self.chart_title.setPlaceholderText("Chart title (optional)")
        for w in [self.kind,self.x,self.y,self.chart_title]:row.addWidget(w)
        gen=QPushButton("Generate chart");gen.setObjectName("Primary");gen.clicked.connect(self.generate);row.addWidget(gen)
        save=QPushButton("Save PNG");save.clicked.connect(self.save);row.addWidget(save);lay.addLayout(row)
        self.canvas=FigureCanvas(Figure(figsize=(9,5)));lay.addWidget(self.canvas,1)
        self.note=QLabel("Choose columns and generate a chart.");self.note.setObjectName("Muted");lay.addWidget(self.note)
    def refresh(self):
        cols=[str(c) for c in self.window.df.columns] if self.window.df is not None else []
        oldx=self.x.currentText();oldy=self.y.currentText()
        self.x.clear();self.y.clear();self.x.addItems(cols);self.y.addItems(cols)
        if oldx in cols:self.x.setCurrentText(oldx)
        if oldy in cols:self.y.setCurrentText(oldy)
    def generate(self):
        if not self.window.require_data():return
        try:
            chart_type=self.kind.currentText()
            fig=create_chart(self.window.df,chart_type,self.x.currentText(),self.y.currentText(),self.chart_title.text() or None)
            self.canvas.figure=fig;self.canvas.draw();self.fig=fig
            self.note.setText(f"Generated {chart_type} chart from {self.window.dataset_name}.")
        except Exception as e:QMessageBox.warning(self,"Chart error",str(e))
    def save(self):
        if self.fig is None:
            QMessageBox.information(self,"No chart","Generate a chart first.");return
        path,_=QFileDialog.getSaveFileName(self,"Save chart",str(EXPORT_DIR/"chart.png"),"PNG (*.png)")
        if path:
            try:save_chart(self.fig,path);self.window.chart_paths.append(path);QMessageBox.information(self,"Saved",f"Chart saved to {path}")
            except Exception as e:QMessageBox.critical(self,"Save failed",str(e))

from PySide6.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,QLineEdit,QMessageBox,QFileDialog
from modules.data_cleaning import fill_missing,remove_duplicates,drop_column,rename_column,convert_column

class CleaningPage(QWidget):
    def __init__(self,window):
        super().__init__();self.window=window
        lay=QVBoxLayout(self);lay.setContentsMargins(28,24,28,24)
        title=QLabel("Data Cleaning");title.setObjectName("PageTitle");lay.addWidget(title)
        self.col=QComboBox();self.method=QComboBox();self.method.addItems(["mean","median","mode","zero","drop"])
        row=QHBoxLayout();row.addWidget(QLabel("Column"));row.addWidget(self.col);row.addWidget(QLabel("Missing value method"));row.addWidget(self.method)
        fill=QPushButton("Apply missing-value method");fill.clicked.connect(self.fill);row.addWidget(fill);lay.addLayout(row)
        row2=QHBoxLayout()
        dup=QPushButton("Remove duplicates");dup.clicked.connect(self.deduplicate);row2.addWidget(dup)
        drop=QPushButton("Drop selected column");drop.clicked.connect(self.drop);row2.addWidget(drop)
        self.newname=QLineEdit();self.newname.setPlaceholderText("New column name");row2.addWidget(self.newname)
        rename=QPushButton("Rename selected column");rename.clicked.connect(self.rename);row2.addWidget(rename)
        lay.addLayout(row2)
        row3=QHBoxLayout();self.dtype=QComboBox();self.dtype.addItems(["numeric","text","datetime"]);conv=QPushButton("Convert selected column");conv.clicked.connect(self.convert);row3.addWidget(self.dtype);row3.addWidget(conv)
        save=QPushButton("Export cleaned dataset");save.setObjectName("Primary");save.clicked.connect(self.export);row3.addWidget(save);lay.addLayout(row3)
        self.status=QLabel("Cleaning changes apply to the working copy, not the original file.");self.status.setObjectName("Muted");lay.addWidget(self.status);lay.addStretch()
    def refresh(self):
        self.col.clear()
        if self.window.df is not None:self.col.addItems([str(c) for c in self.window.df.columns])
    def apply(self,fn):
        if not self.window.require_data():return
        try:
            before=len(self.window.df);self.window.df=fn(self.window.df);self.window.refresh_all()
            self.status.setText(f"Operation complete. Dataset now has {len(self.window.df):,} rows × {len(self.window.df.columns)} columns.")
        except Exception as e:QMessageBox.warning(self,"Cleaning error",str(e))
    def fill(self):self.apply(lambda df:fill_missing(df,self.method.currentText(),[self.col.currentText()] if self.col.currentText() else None))
    def deduplicate(self):self.apply(remove_duplicates)
    def drop(self):
        if self.col.currentText():self.apply(lambda df:drop_column(df,self.col.currentText()))
    def rename(self):
        if self.col.currentText():self.apply(lambda df:rename_column(df,self.col.currentText(),self.newname.text()))
    def convert(self):
        if self.col.currentText():self.apply(lambda df:convert_column(df,self.col.currentText(),self.dtype.currentText()))
    def export(self):
        if not self.window.require_data():return
        path,_=QFileDialog.getSaveFileName(self,"Export cleaned data","cleaned_dataset.csv","CSV (*.csv);;Excel (*.xlsx)")
        if path:
            try:
                if path.lower().endswith(".xlsx"):self.window.df.to_excel(path,index=False)
                else:self.window.df.to_csv(path,index=False)
                QMessageBox.information(self,"Exported",f"Saved cleaned dataset to {path}")
            except Exception as e:QMessageBox.critical(self,"Export failed",str(e))

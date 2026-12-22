# DataInsight Pro

A native Windows desktop data analytics application built with PySide6, Pandas, NumPy, Matplotlib and SQLite/SQLAlchemy.

## Features
- Import CSV, Excel (.xlsx/.xls), and JSON datasets
- Dataset preview, dimensions, data types and descriptive statistics
- Missing-value and duplicate analysis
- Data cleaning: fill missing values, remove duplicates, drop/rename columns, convert types
- Matplotlib charts: bar, line, pie, histogram, scatter, box and correlation heatmap
- SQLite database: save datasets, browse tables, run read-only SQL queries, query history
- Export cleaned data to CSV/Excel, charts to PNG and reports to PDF
- Dark/light theme, recent datasets and background file loading

## Windows setup
```powershell
cd DataInsight-Pro
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

The app creates its SQLite database and required folders automatically in `data/`, `exports/`, and `logs/`.

## Notes
- The default database is SQLite and works offline. SQL query execution is intentionally read-only (`SELECT` and `WITH`) in the GUI.
- Original imported files are not modified. Cleaning operations work on an in-memory working copy; export to save the cleaned result.
- MySQL is not required. The database layer uses SQLAlchemy and can be extended with a MySQL connection URL if needed.
- For a Windows executable, install dependencies and run:
```powershell
pyinstaller --noconfirm --windowed --name DataInsight-Pro main.py
```

## Project structure
```text
DataInsight-Pro/
├── main.py
├── config.py
├── app/
│   ├── __init__.py
│   ├── main_window.py
│   └── styles.py
├── pages/
│   ├── __init__.py
│   ├── dashboard_page.py
│   ├── data_page.py
│   ├── analysis_page.py
│   ├── cleaning_page.py
│   ├── visualization_page.py
│   ├── database_page.py
│   └── reports_page.py
├── modules/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_analysis.py
│   ├── data_cleaning.py
│   ├── visualization.py
│   └── report_generator.py
├── database/
│   ├── __init__.py
│   └── db.py
├── assets/
├── data/
│   └── sample_dataset.csv
├── exports/
├── logs/
└── tests/
```

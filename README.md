# DataInsight Pro

**A Python-Based Desktop Application for Data Analysis and Visualization**

DataInsight Pro is a desktop data analytics application developed using Python. It provides an easy-to-use graphical interface for importing datasets, exploring data, cleaning data, performing statistical analysis, creating visualizations, and exporting analytical results.

The application is designed to simplify common data analysis tasks without requiring users to write Python code for every operation.

---

## Features

### 1. Dataset Import
- Import CSV files.
- Import Excel files.
- Import JSON files.
- Preview imported datasets.
- View dataset dimensions and column information.

### 2. Data Exploration
- View descriptive statistics.
- Identify missing values.
- Check duplicate records.
- Explore data types.
- Analyze numerical columns.
- Calculate correlations between numerical features.

### 3. Data Cleaning
- Handle missing values.
- Remove duplicate records.
- Drop unnecessary columns.
- Rename columns.
- Convert column data types.

### 4. Data Visualization
Create different types of charts to understand your dataset:

- Bar Chart
- Line Chart
- Scatter Plot
- Histogram
- Box Plot
- Pie Chart
- Correlation Heatmap

### 5. Database Management
- Store datasets using SQLite.
- Browse saved database records.
- Execute read-only SQL queries.
- Retrieve stored analytical data.

### 6. Export and Reporting
- Export cleaned datasets to CSV.
- Export datasets to Excel.
- Generate PDF analytical reports.
- Include statistical summaries and visualizations in reports.

### 7. User Interface
- Desktop graphical interface using PySide6.
- Dark and light themes.
- Interactive data tables.
- Dashboard for dataset overview.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PySide6 | Desktop GUI |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| SQLite | Database storage |
| SQLAlchemy | Database integration |
| OpenPyXL | Excel file handling |
| ReportLab | PDF report generation |
| PyInstaller | Optional executable packaging |

---

## Project Structure

```text
DataInsight-Pro/
│
├── app/
│   └── main_window.py
│
├── pages/
│   ├── dashboard.py
│   ├── data_explorer.py
│   ├── data_cleaning.py
│   ├── visualization.py
│   └── reports.py
│
├── modules/
│   ├── data_loader.py
│   ├── data_analyzer.py
│   ├── data_cleaner.py
│   ├── chart_generator.py
│   └── report_generator.py
│
├── database/
│   └── db.py
│
├── tests/
│
├── data/
│   └── sample_data.csv
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: The structure above is a general project overview. Actual filenames may differ depending on your repository version.*

---

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/vipulyadav557/DataInsight-Pro.git
```

### Step 2: Navigate to the Project

```bash
cd DataInsight-Pro
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python main.py
```

The DataInsight Pro desktop application should open in a separate window.

---

## How to Use

1. Launch the application.
2. Import a CSV, Excel, or JSON dataset.
3. Preview the imported data.
4. Explore dataset information and statistical summaries.
5. Identify missing values and duplicate records.
6. Apply the required data-cleaning operations.
7. Generate charts and visualizations.
8. Save data to the database if required.
9. Export the cleaned dataset or generate a PDF report.

---

## Testing

Run the project tests using:

```bash
python -m pytest tests/
```

---

## Project Objectives

- Simplify the data analysis process.
- Provide an interactive desktop environment for data exploration.
- Reduce repetitive manual data-cleaning tasks.
- Make statistical analysis accessible through a graphical interface.
- Present analytical findings through visualizations and reports.

---

## Future Enhancements

- Machine learning integration.
- Advanced statistical analysis.
- Interactive dashboard customization.
- Support for additional data formats.
- Automated data-quality checks.
- Advanced reporting and visualization options.

---

## Author

**Vipul Kumar Yadav**

GitHub: [@vipulyadav557](https://github.com/vipulyadav557)

Project Repository: [DataInsight-Pro](https://github.com/vipulyadav557/DataInsight-Pro)

---

## License

This project is available for educational and learning purposes. Add a suitable open-source license if you want to formally permit reuse and redistribution.

---

**If you find this project useful, consider giving the repository a star!**
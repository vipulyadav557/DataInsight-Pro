import json
from datetime import datetime
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL

engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine, future=True)

def init_db():
    with engine.begin() as conn:
        conn.execute(text('''
            CREATE TABLE IF NOT EXISTS datasets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                source_path TEXT,
                rows_count INTEGER,
                columns_count INTEGER,
                uploaded_at TEXT NOT NULL
            )
        '''))
        conn.execute(text('''
            CREATE TABLE IF NOT EXISTS query_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                query_text TEXT NOT NULL,
                executed_at TEXT NOT NULL,
                row_count INTEGER
            )
        '''))
        conn.execute(text('''
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                dataset_name TEXT NOT NULL,
                analysis_type TEXT NOT NULL,
                summary TEXT,
                created_at TEXT NOT NULL
            )
        '''))

def save_dataset(name, source_path, rows, columns):
    with engine.begin() as conn:
        conn.execute(text('INSERT INTO datasets(name, source_path, rows_count, columns_count, uploaded_at) VALUES (:n,:p,:r,:c,:t)'),
                     {"n": name, "p": str(source_path), "r": int(rows), "c": int(columns), "t": datetime.now().isoformat(timespec="seconds")})

def list_datasets():
    with engine.connect() as conn:
        return conn.execute(text('SELECT id,name,source_path,rows_count,columns_count,uploaded_at FROM datasets ORDER BY id DESC')).mappings().all()

def save_analysis(dataset_name, analysis_type, summary):
    with engine.begin() as conn:
        conn.execute(text('INSERT INTO analysis_history(dataset_name,analysis_type,summary,created_at) VALUES (:d,:a,:s,:t)'),
                     {"d": dataset_name, "a": analysis_type, "s": summary, "t": datetime.now().isoformat(timespec="seconds")})

def list_analysis():
    with engine.connect() as conn:
        return conn.execute(text('SELECT dataset_name,analysis_type,summary,created_at FROM analysis_history ORDER BY id DESC LIMIT 100')).mappings().all()

def run_read_query(query):
    clean = query.strip().lower()
    if not (clean.startswith("select") or clean.startswith("with")):
        raise ValueError("For safety, the SQL console only accepts SELECT or WITH queries.")
    with engine.connect() as conn:
        result = conn.execute(text(query))
        rows = result.fetchall()
        columns = list(result.keys())
        conn.execute(text('INSERT INTO query_history(query_text,executed_at,row_count) VALUES (:q,:t,:r)'),
                     {"q": query, "t": datetime.now().isoformat(timespec="seconds"), "r": len(rows)})
        return columns, rows

def table_names():
    with engine.connect() as conn:
        return conn.execute(text("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")).scalars().all()

def table_preview(table):
    if not table.replace("_", "").isalnum():
        raise ValueError("Invalid table name.")
    with engine.connect() as conn:
        result = conn.execute(text(f'SELECT * FROM "{table}" LIMIT 500'))
        return list(result.keys()), result.fetchall()

def save_dataframe(df, table_name):
    import re
    safe = re.sub(r"\W+", "_", table_name).strip("_").lower() or "dataset"
    df.to_sql(safe, engine, if_exists="replace", index=False)
    return safe

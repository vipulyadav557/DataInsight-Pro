from pathlib import Path

APP_NAME = "DataInsight Pro"
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
EXPORT_DIR = BASE_DIR / "exports"
LOG_DIR = BASE_DIR / "logs"
DB_PATH = DATA_DIR / "datainsight.sqlite3"
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

for folder in (DATA_DIR, EXPORT_DIR, LOG_DIR, BASE_DIR / "assets"):
    folder.mkdir(parents=True, exist_ok=True)

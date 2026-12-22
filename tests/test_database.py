from database.db import init_db, table_names

def test_database_init():
    init_db()
    assert "datasets" in table_names()

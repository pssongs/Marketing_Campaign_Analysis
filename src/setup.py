# src/setup.py
import duckdb
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent   # src/ -> project root
DATA_DIR = PROJECT_ROOT / 'data' / 'raw'

TABLE_NAMES = [
    "channels",
    "campaigns",
    "ad_groups",
    "daily_performance",
    "conversions",
]

def get_connection(data_dir=DATA_DIR):
    con = duckdb.connect(':memory:')
    for table in TABLE_NAMES:
        path = Path(data_dir) / f'{table}.parquet'
        if not path.exists():
            raise FileNotFoundError(f'Missing data file: {path}')
        con.execute(f"""
            CREATE VIEW {table} AS
            SELECT *
            FROM read_parquet('{path.as_posix()}')
        """)
    return con
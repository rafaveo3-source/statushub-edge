from pathlib import Path
import sqlite3


DATABASE_DIR = Path("data")
DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "statushub.db"


def get_connection() -> sqlite3.Connection:
    """
    Retorna uma conexão SQLite.

    Caso o banco ainda não exista,
    ele será criado automaticamente.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection
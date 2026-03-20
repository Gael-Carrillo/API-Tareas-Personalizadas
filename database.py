import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "tareas.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tareas (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo          TEXT    NOT NULL,
            descripcion     TEXT    DEFAULT '',
            estado          TEXT    NOT NULL DEFAULT 'pendiente'
                                    CHECK(estado IN ('pendiente','en_progreso','completada')),
            creada_en       TEXT    NOT NULL,
            actualizada_en  TEXT    NOT NULL
        )
    """)
    conn.commit()
    conn.close()

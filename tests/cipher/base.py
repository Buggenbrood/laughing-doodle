"""Experimental backend, restricted to the temporary TA-775 test database."""
from sqlcipher3 import dbapi2 as cipher
from django.db.backends.sqlite3.base import DatabaseWrapper as SQLite, SQLiteCursorWrapper


class Cursor(cipher.Cursor):
    convert_query = SQLiteCursorWrapper.convert_query

    def execute(self, query, params=None):
        if params is None:
            return super().execute(query)
        return super().execute(self.convert_query(query), params)


def connect(path, key):
    conn = cipher.connect(str(path))
    try:
        conn.execute(f"""PRAGMA key = "x'{key.hex()}'" """)
        if not conn.execute("PRAGMA cipher_version").fetchone():
            raise RuntimeError("SQLCipher fehlt")
        conn.execute("SELECT count(*) FROM sqlite_master")
        conn.execute("PRAGMA temp_store=MEMORY")
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=FULL")
        return conn
    except Exception:
        conn.close()
        raise


class DatabaseWrapper(SQLite):
    Database = cipher

    def get_new_connection(self, conn_params):
        return connect(conn_params['database'], self.settings_dict['TEST_KEY'])

    def create_cursor(self, name=None):
        return self.connection.cursor(factory=Cursor)

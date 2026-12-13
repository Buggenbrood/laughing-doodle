import os
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

import django
from django.db import connection, migrations, transaction
from django.db.migrations.state import ProjectState
from tests.cipher.base import connect, cipher


class CipherProbe(unittest.TestCase):
    def test_ta775(self):
        from django.conf import settings
        with TemporaryDirectory() as folder:
            source = Path(folder) / 'probe.db'
            snapshot = Path(folder) / 'snapshot.db'
            key = os.urandom(32)
            settings.configure(DATABASES={'default': {
                'ENGINE':'tests.cipher', 'NAME':str(source), 'TEST_KEY':key}})
            django.setup()
            self.addCleanup(connection.close)
            migration = migrations.Migration('probe', 'test')
            migration.operations = [migrations.RunSQL('CREATE TABLE probe (value TEXT NOT NULL)')]
            with connection.schema_editor() as editor:
                migration.apply(ProjectState(), editor)
            with transaction.atomic(), connection.cursor() as c:
                c.execute('INSERT INTO probe VALUES (%s)', ['synthetic-only'])
            with self.assertRaises(RuntimeError), transaction.atomic(), connection.cursor() as c:
                c.execute("DELETE FROM probe")
                raise RuntimeError("simulate rollback")
            self.assertTrue(Path(str(source)+'-wal').exists())
            with closing(connect(snapshot, key)) as dest:
                connection.connection.backup(dest)
            connection.close()
            for path in (source, snapshot):
                self.assertNotIn(b'synthetic-only', path.read_bytes())
                with self.assertRaises(cipher.DatabaseError):
                    connect(path, os.urandom(32))
                with closing(connect(path,key)) as db:
                    for pragma, expected in [('journal_mode','wal'), ('synchronous',2),
                                             ('foreign_keys',1), ('integrity_check','ok')]:
                        self.assertEqual(db.execute('PRAGMA '+pragma).fetchone(), (expected,))
                    self.assertEqual(db.execute('PRAGMA cipher_integrity_check').fetchall(), [])
                    self.assertEqual(db.execute('SELECT * FROM probe').fetchall(), [('synthetic-only',)])

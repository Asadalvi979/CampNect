"""MySQL backend variant for TiDB Cloud.

TiDB rejects Django's MySQL form of adding a ForeignKey field to an
existing table: Django emits a single statement that adds the column and
the foreign-key constraint together, e.g.

    ALTER TABLE `core_collaborationpost`
        ADD COLUMN `mentor_id` bigint NULL,
        ADD CONSTRAINT ... FOREIGN KEY (`mentor_id`) REFERENCES ...

TiDB validates the constraint's key column before the new column is
added, so the statement fails with MySQL error 1072:
"Key column 'mentor_id' doesn't exist in table".

Setting ``sql_create_column_inline_fk = None`` makes Django add the
column first and create the foreign key with a separate ALTER TABLE
afterwards, which TiDB accepts. On plain MySQL the behaviour is the
same — the foreign key is still created, just in its own statement —
so local development is unaffected.
"""

from django.db.backends.mysql.base import DatabaseWrapper as MySQLDatabaseWrapper
from django.db.backends.mysql.schema import DatabaseSchemaEditor as MySQLSchemaEditor


class DatabaseSchemaEditor(MySQLSchemaEditor):
    sql_create_column_inline_fk = None


class DatabaseWrapper(MySQLDatabaseWrapper):
    SchemaEditorClass = DatabaseSchemaEditor

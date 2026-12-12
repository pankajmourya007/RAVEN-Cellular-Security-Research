import unittest

from raven.database import Database
from raven.models import Source, SpecificationRecord
from raven.serialization import export_json, import_json


class SerializationTests(unittest.TestCase):
    def test_export_import_round_trip(self) -> None:
        first = Database(":memory:")
        second = Database(":memory:")
        try:
            source = Source(
                title="Source",
                url="https://example.invalid/source",
                publisher="Publisher",
                source_type="standard",
            )
            spec = SpecificationRecord(
                spec_number="TS 33.501",
                title="Security architecture",
                release="17",
                version="17.8.0",
                url="https://example.invalid/spec",
                source_ids=(source.source_id,),
            )
            first.add_many([spec, source])
            count = import_json(second, export_json(first))
            self.assertEqual(count, 2)
            self.assertEqual(first.records(), second.records())
        finally:
            first.close()
            second.close()

    def test_import_rejects_bad_schema_without_partial_write(self) -> None:
        database = Database(":memory:")
        try:
            with self.assertRaisesRegex(ValueError, "schema_version"):
                import_json(database, '{"schema_version": 999, "records": {}}')
            self.assertEqual(database.record_count(), 0)
        finally:
            database.close()

    def test_import_is_atomic_when_a_record_has_unknown_source(self) -> None:
        database = Database(":memory:")
        payload = (
            '{"schema_version":1,"records":{'
            '"source":[],"technique":[{'
            '"title":"Technique","concept":"Concept",'
            '"source_ids":["missing"]}]}}'
        )
        try:
            with self.assertRaisesRegex(ValueError, "Unknown source"):
                import_json(database, payload)
            self.assertEqual(database.record_count(), 0)
        finally:
            database.close()

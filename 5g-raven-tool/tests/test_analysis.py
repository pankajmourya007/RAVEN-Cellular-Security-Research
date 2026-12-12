import hashlib
import tempfile
import unittest
from pathlib import Path

from raven.analysis import record_analysis, sha256_file
from raven.correlation import correlate
from raven.database import Database
from raven.models import Evidence


class AnalysisTests(unittest.TestCase):
    def test_analysis_hash_and_evidence_correlation(self) -> None:
        database = Database(":memory:")
        try:
            with tempfile.TemporaryDirectory() as directory:
                input_path = Path(directory) / "sample.json"
                input_path.write_text('{"synthetic": true}', encoding="utf-8")
                expected_hash = hashlib.sha256(input_path.read_bytes()).hexdigest()

                run = record_analysis(
                    database,
                    analyzer="fixture-analyzer",
                    analyzer_version="0.1",
                    input_path=input_path,
                    result={"classification": "informational"},
                )
                database.add(
                    Evidence(
                        description="Evidence from same fixture",
                        record_type="analysis_run",
                        record_id=run.run_id,
                        sha256=sha256_file(input_path),
                        artifact_name=input_path.name,
                    )
                )

            self.assertEqual(run.input_sha256, expected_hash)
            self.assertEqual(run.analyzer_version, "0.1")
            self.assertTrue(run.timestamp)
            self.assertEqual(len(correlate(database)), 1)
            self.assertEqual(correlate(database)[0].sha256, expected_hash)
        finally:
            database.close()

    def test_correlation_ignores_single_observation(self) -> None:
        database = Database(":memory:")
        try:
            database.add(
                Evidence(
                    description="Single item",
                    record_type="report",
                    record_id="report-1",
                    sha256="b" * 64,
                )
            )
            self.assertEqual(correlate(database), [])
        finally:
            database.close()

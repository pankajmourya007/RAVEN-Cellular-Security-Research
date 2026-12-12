import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from raven.cli import main


class CliTests(unittest.TestCase):
    def test_source_search_and_json_export(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            database = str(Path(directory) / "research.sqlite3")
            exported = str(Path(directory) / "export.json")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(
                    main(
                        [
                            "--db",
                            database,
                            "source",
                            "add",
                            "--title",
                            "3GPP reference",
                            "--url",
                            "https://example.invalid/3gpp",
                            "--publisher",
                            "Example",
                            "--source-type",
                            "standard",
                        ]
                    ),
                    0,
                )
                self.assertEqual(
                    main(["--db", database, "knowledge", "search", "3gpp"]),
                    0,
                )
                self.assertEqual(main(["--db", database, "data", "export", exported]), 0)

            self.assertIn("3GPP reference", output.getvalue())
            bundle = json.loads(Path(exported).read_text(encoding="utf-8"))
            self.assertEqual(len(bundle["records"]["source"]), 1)

    def test_database_flag_must_precede_command(self) -> None:
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as raised:
                main(["version", "--db", "research.sqlite3"])
        self.assertEqual(raised.exception.code, 2)

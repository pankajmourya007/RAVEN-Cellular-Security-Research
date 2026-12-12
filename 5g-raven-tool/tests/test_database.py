import unittest

from raven.database import Database
from raven.models import (
    Evidence,
    Source,
    SpecificationRecord,
    TechniqueRecord,
    VulnerabilityRecord,
)


class DatabaseTests(unittest.TestCase):
    def setUp(self) -> None:
        self.database = Database(":memory:")

    def tearDown(self) -> None:
        self.database.close()

    def test_round_trip_all_research_record_kinds(self) -> None:
        source = Source(
            title="Standard reference",
            url="https://example.invalid/spec",
            publisher="Example publisher",
            source_type="standard",
        )
        evidence = Evidence(
            description="Documented observation",
            record_type="specification",
            record_id="spec-1",
            source_id=source.source_id,
            sha256="a" * 64,
        )
        records = [
            source,
            evidence,
            VulnerabilityRecord(
                title="Advisory entry",
                product="Example product",
                description="Source-attributed record",
                cve_id="CVE-2099-0001",
                affected_versions=("1.0",),
                source_ids=(source.source_id,),
            ),
            SpecificationRecord(
                spec_number="TS 23.501",
                title="System architecture",
                release="17",
                version="17.10.0",
                url="https://example.invalid/ts",
                source_ids=(source.source_id,),
            ),
            TechniqueRecord(
                title="Research concept",
                concept="A documented concept",
                components=("AMF",),
                source_ids=(source.source_id,),
            ),
        ]
        self.database.add_many(records)
        stored = self.database.records()
        self.assertEqual(len(stored), len(records))
        self.assertEqual(self.database.record_count(), len(records))
        self.assertIn(evidence, stored)
        self.assertIn(records[2], stored)
        self.assertIn(records[3], stored)
        self.assertIn(records[4], stored)

    def test_unknown_source_is_rejected(self) -> None:
        record = TechniqueRecord(
            title="Unlinked",
            concept="Should not be stored",
            source_ids=("missing-source",),
        )
        with self.assertRaisesRegex(ValueError, "Unknown source"):
            self.database.add(record)
        self.assertEqual(self.database.record_count(), 0)

    def test_duplicate_cve_is_rejected(self) -> None:
        first = VulnerabilityRecord(
            title="First",
            product="Product",
            description="Record",
            cve_id="CVE-2099-0002",
        )
        second = VulnerabilityRecord(
            title="Second",
            product="Product",
            description="Record",
            cve_id="CVE-2099-0002",
        )
        self.database.add(first)
        with self.assertRaisesRegex(ValueError, "UNIQUE"):
            self.database.add(second)

    def test_invalid_cve_identifier_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "CVE-YYYY-NNNN"):
            VulnerabilityRecord(
                title="Malformed identifier",
                product="Product",
                description="Record",
                cve_id="CVE-not-a-valid-id",
            )

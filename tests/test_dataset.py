import csv
import io
import json
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from scripts import export

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
COMMON_FIELDS = {
    "name", "category", "what_you_get", "how_to_get_it", "requirements", "catch",
    "no_card_status", "official_source_url", "date_checked", "page_url",
}
REQUIRED_FIELDS = {
    "tools": COMMON_FIELDS | {"limits_unpublished", "last_changed"},
    "promos": COMMON_FIELDS | {"title", "expires"},
    "dropped": {"name", "reason"},
}
FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as source:
        rows = csv.DictReader(source)
        return rows.fieldnames, list(rows)


class DatasetTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.datasets = {name: read_json(DATA / f"{name}.json") for name in REQUIRED_FIELDS}

    def test_published_json_has_nonempty_datasets_and_required_fields(self):
        for name, rows in self.datasets.items():
            with self.subTest(dataset=name):
                self.assertIsInstance(rows, list)
                self.assertTrue(rows)
                for index, row in enumerate(rows, 1):
                    self.assertIsInstance(row, dict)
                    self.assertFalse(REQUIRED_FIELDS[name] - row.keys(), f"{name} record {index}")

    def test_published_csv_matches_json_and_has_no_formula_prefixes(self):
        for name in ("tools", "promos"):
            with self.subTest(dataset=name):
                headers, rows = read_csv(DATA / f"{name}.csv")
                self.assertCountEqual(headers, REQUIRED_FIELDS[name])
                expected = [
                    {key: str(export.sanitize_csv_cell(value)) for key, value in row.items()}
                    for row in self.datasets[name]
                ]
                self.assertEqual(rows, expected)
                for index, cells in enumerate([headers] + [list(row.values()) for row in rows], 1):
                    self.assertFalse(any(cell.startswith(FORMULA_PREFIXES) for cell in cells),
                                     f"{name} CSV record {index}")

    def test_published_urls_pass_official_validation(self):
        for name in ("tools", "promos"):
            for index, record in enumerate(self.datasets[name], 1):
                for field in ("official_source_url", "page_url"):
                    with self.subTest(dataset=name, record=index, field=field):
                        self.assertEqual(export.official(record[field]), record[field])

    def test_readme_mentions_exact_dataset_counts_and_latest_date(self):
        tools = self.datasets["tools"]
        promos = self.datasets["promos"]
        latest = max(row["date_checked"] for row in tools + promos)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"| {len(tools)} tools with active free tiers |", readme)
        self.assertIn(f"| {len(promos)} promos, credits and startup programs |", readme)
        self.assertIn(f"last%20checked-{latest.replace('-', '--')}-blue", readme)


class ExportTest(unittest.TestCase):
    def setUp(self):
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)
        self.src = Path(temp_dir.name) / "source"
        self.root = Path(temp_dir.name) / "output"
        self.src.mkdir()
        (self.root / "scripts").mkdir(parents=True)
        self.template = self.root / "scripts" / "README.template.md"
        shutil.copyfile(ROOT / "scripts" / "README.template.md", self.template)
        self.inputs = {
            "tools.json": [{
                "name": "Café Tool", "category": "Dev Tools", "get": "Free | plan",
                "how": "=Example", "credit_card_required": "No (free plan)",
                "facts_source": "https://tool.example/pricing", "facts_checked": "2026-12-05",
                "limits_unpublished": True,
            }],
            "promos.json": [{
                "tool": "Example Promo", "type": "Startup credits", "title": "+Bonus",
                "source": "https://promo.example/credits", "verified": "2026-12-06",
                "expires": "Ongoing",
            }],
            "dropped.json": [["Retired Tool", "Free plan ended"]],
            "changelog.json": {"cafe-tool": "Updated pricing"},
        }
        for name, value in self.inputs.items():
            self.write_input(name, value)

    def write_input(self, name, value):
        (self.src / name).write_text(json.dumps(value), encoding="utf-8")

    def test_official_accepts_https_and_rejects_invalid_or_affiliate_urls(self):
        valid = "https://example.com/pricing?plan=free"
        self.assertEqual(export.official(valid), valid)
        for url in ("http://example.com", "javascript:void(0)", "https:///pricing", "",
                    "https://user:pass@example.com", "https://user@example.com", "https://@example.com",
                    "https://example.com/?ref=1", "https://example.com/?ref=",
                    "https://example.com/affiliate/program"):
            with self.subTest(url=url), self.assertRaises(SystemExit):
                export.official(url)

    def test_sanitize_csv_cell(self):
        for prefix in FORMULA_PREFIXES:
            with self.subTest(prefix=prefix):
                self.assertEqual(export.sanitize_csv_cell(prefix + "value"), "'" + prefix + "value")
        for value in ("", "free", "'=text", False, -1, None):
            with self.subTest(value=value):
                self.assertEqual(export.sanitize_csv_cell(value), value)

    def test_export_generates_dataset_csv_readme_and_changelog(self):
        summary = io.StringIO()
        with redirect_stdout(summary):
            export.export(self.src, self.root)
        data = self.root / "data"
        tools = read_json(data / "tools.json")
        promos = read_json(data / "promos.json")
        self.assertEqual(tools, [{
            "name": "Café Tool", "category": "Dev Tools", "what_you_get": "Free | plan",
            "how_to_get_it": "=Example", "requirements": "", "catch": "",
            "no_card_status": "No (free plan)", "official_source_url": "https://tool.example/pricing",
            "date_checked": "2026-12-05", "page_url": "https://freetierfinder.com/tool/caf-tool",
            "limits_unpublished": True, "last_changed": "2026-12-05",
        }])
        self.assertEqual(promos, [{
            "name": "Example Promo", "category": "Startup credits", "what_you_get": "",
            "how_to_get_it": "", "requirements": "", "catch": "",
            "no_card_status": "Not stated by vendor", "official_source_url": "https://promo.example/credits",
            "date_checked": "2026-12-06", "page_url": "https://freetierfinder.com/promo/example-promo",
            "title": "+Bonus", "expires": "Ongoing",
        }])
        self.assertEqual(read_json(data / "dropped.json"), [{"name": "Retired Tool", "reason": "Free plan ended"}])
        for name, (record,), field in (("tools", tools, "how_to_get_it"), ("promos", promos, "title")):
            with self.subTest(dataset=name):
                headers, rows = read_csv(data / f"{name}.csv")
                self.assertCountEqual(headers, REQUIRED_FIELDS[name])
                expected = {key: str(value) for key, value in record.items()}
                expected[field] = "'" + expected[field]
                self.assertEqual(rows, [expected])
        readme = (self.root / "README.md").read_text(encoding="utf-8")
        self.assertIn("last%20checked-2026--12--06-blue", readme)
        self.assertIn("tools-1-informational", readme)
        self.assertIn("promos-1-informational", readme)
        self.assertIn(r"[Café Tool](https://freetierfinder.com/tool/caf-tool) | Free \| plan", readme)
        self.assertIn("[Example Promo: +Bonus](https://freetierfinder.com/promo/example-promo)", readme)
        changelog = (self.root / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("## 2026-12-06", changelog)
        self.assertIn("- Dataset published: 1 tools, 1 promos, 1 retired entries.", changelog)
        self.assertIn("- cafe-tool: Updated pricing", changelog)
        self.assertEqual(summary.getvalue(),
                         "no_card=1 tools=1 promos=1 dropped=1 categories=1 latest=2026-12-06\n")

    def test_export_writes_header_for_empty_promos(self):
        self.write_input("promos.json", [])
        with redirect_stdout(io.StringIO()):
            export.export(self.src, self.root)
        self.assertEqual(read_json(self.root / "data" / "promos.json"), [])
        fields, rows = read_csv(self.root / "data" / "promos.csv")
        self.assertCountEqual(fields, REQUIRED_FIELDS["promos"])
        self.assertEqual(rows, [])

    def assert_no_outputs_written(self):
        self.assertFalse((self.root / "data").exists())
        self.assertFalse((self.root / "README.md").exists())
        self.assertFalse((self.root / "CHANGELOG.md").exists())

    def test_export_does_not_write_outputs_when_required_input_is_missing(self):
        for path in [self.src / name for name in self.inputs] + [self.template]:
            with self.subTest(file=path.name):
                original = path.read_bytes()
                path.unlink()
                try:
                    with self.assertRaises(FileNotFoundError):
                        export.export(self.src, self.root)
                    self.assert_no_outputs_written()
                finally:
                    path.write_bytes(original)

    def test_export_does_not_write_outputs_when_changelog_is_malformed(self):
        (self.src / "changelog.json").write_text("{", encoding="utf-8")
        with self.assertRaises(json.JSONDecodeError):
            export.export(self.src, self.root)
        self.assert_no_outputs_written()
        self.write_input("changelog.json", {"cafe-tool": 1})
        with self.assertRaises(AttributeError):
            export.export(self.src, self.root)
        self.assert_no_outputs_written()

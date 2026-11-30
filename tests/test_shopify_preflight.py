import csv
import tempfile
import unittest
from pathlib import Path

from shopify_preflight import inspect_csv, write_csv


class InspectCsvTests(unittest.TestCase):
    def inspect_text(self, text):
        temp = tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".csv", delete=False, newline=""
        )
        try:
            temp.write(text)
            temp.close()
            return inspect_csv(Path(temp.name))
        finally:
            Path(temp.name).unlink(missing_ok=True)

    def test_valid_file_has_no_findings(self):
        result = self.inspect_text(
            "Handle,Title,Variant SKU\nitem-a,Item A,SKU-1\n"
        )
        self.assertEqual(result["findings"], [])
        self.assertEqual(result["data_row_count"], 1)

    def test_missing_required_columns_are_errors(self):
        result = self.inspect_text("Name,Price\nItem,10\n")
        fields = {item["field"] for item in result["findings"]}
        self.assertIn("Handle", fields)
        self.assertIn("Title", fields)
        title_issue = next(x for x in result["findings"] if x["field"] == "Title")
        handle_issue = next(x for x in result["findings"] if x["field"] == "Handle")
        self.assertEqual(title_issue["severity"], "error")
        self.assertEqual(handle_issue["severity"], "warning")

    def test_blank_handle_is_reported(self):
        result = self.inspect_text("Handle,Title\n,Item A\n")
        issue = next(x for x in result["findings"] if x["field"] == "Handle")
        self.assertEqual(issue["row"], 2)
        self.assertEqual(issue["severity"], "error")

    def test_duplicate_headers_are_reported_case_insensitively(self):
        result = self.inspect_text("Handle,Title,title \nitem-a,First,Second\n")
        issues = [x for x in result["findings"] if x["field"] == "Duplicate header"]
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0]["row"], 1)
        self.assertIn("column 2", issues[0]["message"])
        self.assertEqual(result["headers"], ["Handle", "Title", "title "])

    def test_repeated_handles_are_allowed_but_duplicate_skus_are_reported(self):
        result = self.inspect_text(
            "Handle,Title,Variant SKU\n"
            "item-a,First,SKU-1\n"
            "item-a,Second,SKU-1\n"
        )
        messages = " ".join(item["message"] for item in result["findings"])
        self.assertNotIn("Duplicate handle", messages)
        self.assertIn("Duplicate SKU", messages)

    def test_quoted_commas_are_parsed(self):
        result = self.inspect_text(
            'Handle,Title,Description\nitem-a,"A, B","Text, with comma"\n'
        )
        self.assertEqual(result["rows"][0][1], "A, B")
        self.assertEqual(result["findings"], [])

    def test_short_and_long_rows_are_preserved(self):
        result = self.inspect_text(
            "Handle,Title\nitem-a,Item A\nitem-b,Item B,extra-value\n"
        )
        self.assertEqual(result["headers"], ["Handle", "Title", "Extra Column 1"])
        self.assertEqual(result["rows"][0], ["item-a", "Item A", ""])
        self.assertEqual(result["rows"][1], ["item-b", "Item B", "extra-value"])
        self.assertTrue(any(x["field"] == "Row width" for x in result["findings"]))

    def test_utf8_bom_is_supported(self):
        result = self.inspect_text(
            "\ufeffHandle,Title\nitem-a,Item A\n"
        )
        self.assertEqual(result["headers"], ["Handle", "Title"])
        self.assertEqual(result["findings"], [])

    def test_empty_file_is_rejected(self):
        with self.assertRaises(ValueError):
            self.inspect_text("")

    def test_duplicate_headers_are_not_dropped(self):
        result = self.inspect_text(
            "Handle,Title,Title\nitem-a,First,Second\n"
        )
        self.assertEqual(result["headers"], ["Handle", "Title", "Title"])
        self.assertTrue(any(x["field"] == "Duplicate header" for x in result["findings"]))


if __name__ == "__main__":
    unittest.main()

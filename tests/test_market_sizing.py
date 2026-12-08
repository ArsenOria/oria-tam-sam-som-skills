"""Regression tests for the portable market-sizing and sensitivity commands."""

from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
SIZING_SCRIPT = ROOT / "skills/tam-sam-som/scripts/size_market.py"
SENSITIVITY_SCRIPT = ROOT / "skills/market-sensitivity/scripts/build_sensitivity.py"


def load_module(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SIZING = load_module("size_market", SIZING_SCRIPT)
SENSITIVITY = load_module("build_sensitivity", SENSITIVITY_SCRIPT)


class MarketSizingTests(unittest.TestCase):
    def setUp(self):
        self.market = json.loads((ROOT / "examples/market-inputs.json").read_text())
        self.sensitivity = json.loads((ROOT / "examples/sensitivity-inputs.json").read_text())

    def test_examples_match_cli_output(self):
        for script, source, expected in (
            (SIZING_SCRIPT, "market-inputs.json", "market-sizing.md"),
            (SENSITIVITY_SCRIPT, "sensitivity-inputs.json", "som-sensitivity.md"),
        ):
            with self.subTest(script=script):
                report = subprocess.check_output(
                    [sys.executable, "-B", str(script), f"examples/{source}"], cwd=ROOT
                )
                self.assertEqual(report, (ROOT / "examples" / expected).read_bytes())

    def test_market_arithmetic_and_endpoint(self):
        report = SIZING.build_report(self.market)
        for expected in (
            "| TAM | 12,000 | USD 57,600,000.00 |",
            "| SAM | 3,000 | USD 14,400,000.00 |",
            "| SOM | 180 | USD 864,000.00 |",
            "**SOM endpoint** — 2029-12-31",
        ):
            self.assertIn(expected, report)

    def test_rejects_bad_cohort_counts_and_order(self):
        for value in (True, -1, 180.0, "180", 3001):
            with self.subTest(value=value):
                self.market["som"]["customers"] = value
                with self.assertRaises(ValueError):
                    SIZING.build_report(self.market)
        self.market["sam"]["customers"] = 12001
        self.market["som"]["customers"] = 180
        with self.assertRaisesRegex(ValueError, "SOM ≤ SAM ≤ TAM"):
            SIZING.build_report(self.market)

    def test_zero_market_counts(self):
        for tier in ("tam", "sam", "som"):
            self.market[tier]["customers"] = 0
        self.assertIn("| SOM | 0 | USD 0.00 |", SIZING.build_report(self.market))

    def test_rejects_bad_contract_values(self):
        for value in (False, None, "-1", "NaN", "Infinity", "0.001", "USD 4"):
            with self.subTest(value=value):
                self.market["annual_contract_value"] = value
                with self.assertRaisesRegex(ValueError, "annual_contract_value"):
                    SIZING.build_report(self.market)

    def test_exact_cents_and_currency(self):
        self.market["annual_contract_value"] = "0.07"
        self.market["currency"] = "EUR"
        self.market["som"]["customers"] = 3
        self.assertIn("| SOM | 3 | EUR 0.21 |", SIZING.build_report(self.market))

    def test_invalid_date_and_empty_source(self):
        for key, value in (("som_by", "2024-01-01"), ("count_as_of", "2026-02-31"),
                           ("price_source", ""), ("currency", "usd")):
            with self.subTest(key=key):
                market = deepcopy(self.market)
                market[key] = value
                with self.assertRaises(ValueError):
                    SIZING.build_report(market)

    def test_escapes_supplied_markdown_in_table(self):
        self.market["som"]["source"] = "Summary | Section [A]"
        self.assertIn(r"Summary \| Section \[A\]", SIZING.build_report(self.market))

    def test_grid_orders_and_highlights_base_case(self):
        self.sensitivity["customer_options"].reverse()
        self.sensitivity["price_options"].reverse()
        report = SENSITIVITY.build_report(self.sensitivity)
        self.assertIn("| Endpoint units | USD 4,000.00 | USD 4,800.00 | USD 5,600.00 |", report)
        self.assertIn("| 90 | USD 360,000.00 | USD 432,000.00 | USD 504,000.00 |", report)
        self.assertIn("| 180 | USD 720,000.00 | **USD 864,000.00** | USD 1,008,000.00 |", report)
        self.assertIn("| 270 | USD 1,080,000.00 | USD 1,296,000.00 | USD 1,512,000.00 |", report)

    def test_grid_rejects_out_of_sam_and_absent_base(self):
        self.sensitivity["customer_options"][0]["customers"] = 3001
        with self.assertRaisesRegex(ValueError, "at most sam_customers"):
            SENSITIVITY.build_report(self.sensitivity)
        self.sensitivity["customer_options"][0]["customers"] = 90
        self.sensitivity["base_annual_contract_value"] = "4801"
        with self.assertRaisesRegex(ValueError, "must occur"):
            SENSITIVITY.build_report(self.sensitivity)

    def test_grid_rejects_duplicate_values_and_missing_locators(self):
        self.sensitivity["price_options"].append({"annual_contract_value": "4800.00", "source": "Duplicate"})
        with self.assertRaisesRegex(ValueError, "duplicate"):
            SENSITIVITY.build_report(self.sensitivity)
        self.sensitivity["price_options"].pop()
        self.sensitivity["customer_options"][0]["source"] = ""
        with self.assertRaisesRegex(ValueError, "customer_options.source"):
            SENSITIVITY.build_report(self.sensitivity)

    def test_grid_accepts_zero_and_same_day_endpoint(self):
        self.sensitivity.update(sam_customers=0, base_customers=0, som_by=self.sensitivity["count_as_of"])
        self.sensitivity["customer_options"] = [{"customers": 0, "source": "Synthetic empty sample"}]
        report = SENSITIVITY.build_report(self.sensitivity)
        self.assertIn("| 0 | USD 0.00 | **USD 0.00** | USD 0.00 |", report)

    def test_out_of_range_json_number_is_reported_without_traceback(self):
        with TemporaryDirectory() as workdir:
            path = Path(workdir) / "input.json"
            path.write_text('{"annual_contract_value": 1e9999999999999999999999999}')
            for script in (SIZING_SCRIPT, SENSITIVITY_SCRIPT):
                with self.subTest(script=script):
                    result = subprocess.run([sys.executable, "-B", str(script), str(path)],
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("outside the supported decimal range", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()

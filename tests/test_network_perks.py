"""Standalone Mastercard hotel-status perks: schema, expiry, export, and no card attachment."""
import copy
import json
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import network_perks  # noqa: E402
from sgcards_lib import card_files, load_yaml  # noqa: E402


class TestNetworkPerks(unittest.TestCase):
    def setUp(self):
        self.doc = network_perks.load_perks()

    def test_two_standalone_mastercard_perks(self):
        ids = [p["id"] for p in self.doc["perks"]]
        self.assertEqual(ids, ["mastercard-gha-discovery", "mastercard-wyndham-rewards"])
        self.assertEqual(self.doc["consumer"]["card_tier"], "unknown")
        self.assertEqual(self.doc["consumer"]["card_tier_prompt"], "check your card's tier")
        self.assertIs(self.doc["consumer"]["affects_earn_rates"], False)
        self.assertIs(self.doc["consumer"]["affects_card_ranking"], False)
        self.assertIn("World Select", self.doc["consumer"]["unmapped_mastercard_tiers"])

    def test_no_card_files_gain_a_tier_or_perk(self):
        for path in card_files():
            doc = load_yaml(path)
            self.assertNotIn("network_tier", doc, path.name)
            self.assertNotIn("perks", doc, path.name)
            self.assertNotIn("network_perks", doc, path.name)

    def test_world_select_is_not_mapped(self):
        for perk in self.doc["perks"]:
            for row in perk["tier_table"]:
                self.assertNotIn("World Select", row["mastercard_tiers"])

    def test_end_date_inclusive_then_hidden(self):
        for perk in self.doc["perks"]:
            self.assertEqual(str(perk["effective_to"]["value"]), "2026-12-31")
            self.assertFalse(network_perks.perk_hidden(perk, date(2026, 12, 30)))
            self.assertFalse(network_perks.perk_hidden(perk, date(2026, 12, 31)))
            self.assertTrue(network_perks.perk_hidden(perk, date(2027, 1, 1)))

    def test_export_matches_yaml_and_index_shape_is_unchanged(self):
        self.assertTrue(network_perks.export_is_current(), "run python scripts/build_index.py")
        export = json.loads((ROOT / "data" / "network_perks.json").read_text())
        self.assertEqual(export["count"], 2)
        self.assertEqual(export["consumer"]["timezone"], "Asia/Singapore")
        self.assertTrue(export["consumer"]["hide_after_effective_to"])
        idx = json.loads((ROOT / "data" / "index.json").read_text())
        self.assertEqual(set(idx), {"description", "paths", "count", "cards"})
        for card in idx["cards"]:
            self.assertEqual(set(card), {"id", "issuer", "name", "path"})

    def test_repo_validate_sees_perks(self):
        out = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate.py"), "--json", "--today", "2026-12-31"],
            capture_output=True, text=True,
        )
        res = json.loads(out.stdout)
        # The date is pinned for the perks, so errors about newer facts on cards don't matter here.
        self.assertEqual([e for e in res["errors"] if e.startswith("network_perks")], [])
        self.assertEqual(res["stats"]["network_perks"], 2)

    def test_validate_warns_after_end_date(self):
        _, warnings = network_perks.perk_problems(self.doc, date(2027, 1, 1))
        self.assertTrue(any("hide it" in w for w in warnings), warnings)
        self.assertTrue(all(network_perks.perk_hidden(p, date(2027, 1, 1)) for p in self.doc["perks"]))

    def test_world_select_mapping_fails(self):
        doc = copy.deepcopy(self.doc)
        doc["perks"][0]["tier_table"][0]["mastercard_tiers"].append("World Select")
        errors, _ = network_perks.perk_problems(doc, date(2026, 12, 30))
        self.assertTrue(any("World Select" in e for e in errors), errors)

    def test_missing_end_date_fails(self):
        doc = copy.deepcopy(self.doc)
        doc["perks"][0]["effective_to"]["value"] = None
        errors, _ = network_perks.perk_problems(doc, date(2026, 12, 30))
        self.assertTrue(any("effective_to is required" in e for e in errors), errors)

    def test_tier_missing_from_quote_fails(self):
        doc = copy.deepcopy(self.doc)
        doc["perks"][0]["tier_table"][1]["mastercard_tiers"] = ["World Elite"]
        errors, _ = network_perks.perk_problems(doc, date(2026, 12, 30))
        self.assertTrue(any("World Elite" in e and "not in the quote" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()

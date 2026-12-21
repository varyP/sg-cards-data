"""Grok Bot skill snapshots under bot/skills/ must stay aligned with the live repo files.

Run with: python -m unittest discover -s tests -v
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import sync_skill_refs  # noqa: E402

SKILL_DIR = ROOT / "bot" / "skills" / "sg-cards-guide-rules"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS = SKILL_DIR / "references"


class TestSkillSnapshots(unittest.TestCase):
    """Bundled references/ copies are exact snapshots; card YAMLs stay unbundled."""

    def test_check_script_passes(self):
        out = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "sync_skill_refs.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(out.returncode, 0, out.stdout + out.stderr)

    def test_system_prompt_snapshot_matches(self):
        self.assertEqual(
            (REFS / "system_prompt.md").read_bytes(),
            (ROOT / "bot" / "system_prompt.md").read_bytes(),
            "run python scripts/sync_skill_refs.py",
        )

    def test_index_snapshot_matches(self):
        self.assertEqual(
            (REFS / "index.json").read_bytes(),
            (ROOT / "data" / "index.json").read_bytes(),
            "run python scripts/sync_skill_refs.py",
        )

    def test_skill_rules_version_matches_system_prompt(self):
        live = sync_skill_refs.rules_version((ROOT / "bot" / "system_prompt.md").read_text())
        meta = sync_skill_refs.skill_meta(SKILL_MD.read_text())
        self.assertEqual(meta["prompt_version"], live)
        self.assertEqual(meta["expect_version"], live)
        bundled = sync_skill_refs.rules_version((REFS / "system_prompt.md").read_text())
        self.assertEqual(bundled, live)

    def test_skill_frontmatter(self):
        text = SKILL_MD.read_text()
        self.assertTrue(text.startswith("---\nname: sg-cards-guide-rules\n"))
        self.assertIn(
            'description: "Use this for every Singapore credit card question: how to load the '
            'open sg-cards-data dataset, cite figures, and the hard rules that always apply."',
            text.split("---", 2)[1],
        )

    def test_card_yamls_are_not_bundled(self):
        names = sorted(p.name for p in REFS.iterdir() if p.is_file())
        self.assertEqual(names, ["index.json", "system_prompt.md"])
        self.assertFalse(any(REFS.rglob("*.yaml")))
        skill = SKILL_MD.read_text().lower()
        self.assertIn("card files are not bundled", skill)
        self.assertIn("re-verified weekly", skill)

    def test_raw_urls_use_repo_owner_placeholder(self):
        text = SKILL_MD.read_text()
        self.assertIn("https://raw.githubusercontent.com/<repo owner>/sg-cards-data/main/", text)
        self.assertNotIn("{{REPO_OWNER}}", text)
        self.assertNotRegex(text, r"raw\.githubusercontent\.com/(?!<repo owner>/)")

    def test_index_snapshot_count_matches_skill(self):
        idx = json.loads((REFS / "index.json").read_text())
        meta = sync_skill_refs.skill_meta(SKILL_MD.read_text())
        self.assertEqual(meta["index_count"], str(idx["count"]))
        self.assertEqual(idx["count"], len(idx["cards"]))


class TestGettingStartedSkill(unittest.TestCase):
    """Canonical copy of the installed user-facing onboarding skill, not a maintainer guide."""

    def test_is_user_facing_onboarding(self):
        path = ROOT / "bot" / "skills" / "sg-cards-getting-started" / "SKILL.md"
        text = path.read_text()
        self.assertTrue(text.startswith("---\nname: sg-cards-getting-started\n"))
        self.assertIn("skippable card-profile onboarding", text)
        self.assertIn("What do you want from a card?", text)
        self.assertIn("sg-cards-guide-rules", text)
        self.assertNotIn("sync_skill_refs.py", text)
        self.assertNotIn("references/system_prompt.md", text)

    def test_skills_dir_has_only_the_two_canonical_skills(self):
        names = sorted(p.name for p in (ROOT / "bot" / "skills").iterdir() if p.is_dir())
        self.assertEqual(names, ["sg-cards-getting-started", "sg-cards-guide-rules"])


if __name__ == "__main__":
    unittest.main()

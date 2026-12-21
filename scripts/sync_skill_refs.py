#!/usr/bin/env python3
"""Copy bot/system_prompt.md and data/index.json into the Grok Bot skill references/.

Grok Bot (Desktop 1.12.1+) can keep files with a skill and read them without starting a computer.
`bot/skills/sg-cards-guide-rules/` bundles two snapshots so the skill can fall back when the live
raw files cannot be loaded:

  bot/system_prompt.md  ->  bot/skills/sg-cards-guide-rules/references/system_prompt.md
  data/index.json       ->  bot/skills/sg-cards-guide-rules/references/index.json

Card YAML files are not copied. The dataset is re-verified weekly, so card facts stay live-fetched.

The helper also rewrites the Rules version, card count and snapshot date in
`bot/skills/sg-cards-guide-rules/SKILL.md` so those lines stay aligned with the sources.

Usage:
  python scripts/sync_skill_refs.py           # write the snapshots and SKILL.md metadata
  python scripts/sync_skill_refs.py --check   # exit 1 if the snapshots or SKILL.md drifted
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "bot" / "skills" / "sg-cards-guide-rules"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS = SKILL_DIR / "references"
SRC_PROMPT = ROOT / "bot" / "system_prompt.md"
SRC_INDEX = ROOT / "data" / "index.json"
DST_PROMPT = REFS / "system_prompt.md"
DST_INDEX = REFS / "index.json"

VERSION_RE = re.compile(r"^Rules version: (\d{4}-\d{2}-\d{2}\.\d+)\s*$", re.M)
SKILL_PROMPT_RE = re.compile(
    r"(`references/system_prompt\.md`: snapshot of `bot/system_prompt\.md` on `main`, "
    r"Rules version )(\d{4}-\d{2}-\d{2}\.\d+)(, taken )(\d{4}-\d{2}-\d{2})(\.)"
)
SKILL_INDEX_RE = re.compile(
    r"(`references/index\.json`: snapshot of `data/index\.json` on `main` \()(\d+)( cards\), taken )"
    r"(\d{4}-\d{2}-\d{2})(\.)"
)
SKILL_EXPECT_RE = re.compile(
    r"(Fetch the live rules \(expect Rules version )(\d{4}-\d{2}-\d{2}\.\d+)( or later\))"
)


def today_sgt() -> str:
    return datetime.now(ZoneInfo("Asia/Singapore")).date().isoformat()


def rules_version(text: str) -> str:
    m = VERSION_RE.search(text)
    if not m:
        raise SystemExit("bot/system_prompt.md is missing a 'Rules version: YYYY-MM-DD.N' line")
    return m.group(1)


def card_count(index_text: str) -> int:
    data = json.loads(index_text)
    count = data.get("count")
    cards = data.get("cards")
    if not isinstance(count, int) or not isinstance(cards, list) or count != len(cards):
        raise SystemExit("data/index.json count does not match its cards list")
    return count


def skill_meta(skill_text: str) -> dict[str, str]:
    prompt = SKILL_PROMPT_RE.search(skill_text)
    index = SKILL_INDEX_RE.search(skill_text)
    expect = SKILL_EXPECT_RE.search(skill_text)
    if not (prompt and index and expect):
        raise SystemExit(
            "sg-cards-guide-rules/SKILL.md is missing the snapshot or expected Rules version lines"
        )
    return {
        "prompt_version": prompt.group(2),
        "prompt_date": prompt.group(4),
        "index_count": index.group(2),
        "index_date": index.group(4),
        "expect_version": expect.group(2),
    }


def drift_errors() -> list[str]:
    errors: list[str] = []
    if not SKILL_MD.is_file():
        return [f"missing {SKILL_MD.relative_to(ROOT)}"]
    if not DST_PROMPT.is_file():
        errors.append(f"missing {DST_PROMPT.relative_to(ROOT)}")
    elif DST_PROMPT.read_bytes() != SRC_PROMPT.read_bytes():
        errors.append(
            f"{DST_PROMPT.relative_to(ROOT)} does not match {SRC_PROMPT.relative_to(ROOT)}: "
            "run python scripts/sync_skill_refs.py"
        )
    if not DST_INDEX.is_file():
        errors.append(f"missing {DST_INDEX.relative_to(ROOT)}")
    elif DST_INDEX.read_bytes() != SRC_INDEX.read_bytes():
        errors.append(
            f"{DST_INDEX.relative_to(ROOT)} does not match {SRC_INDEX.relative_to(ROOT)}: "
            "run python scripts/sync_skill_refs.py"
        )
    live_version = rules_version(SRC_PROMPT.read_text())
    live_count = str(card_count(SRC_INDEX.read_text()))
    try:
        meta = skill_meta(SKILL_MD.read_text())
    except SystemExit as exc:
        errors.append(str(exc))
        return errors
    if meta["prompt_version"] != live_version:
        errors.append(
            f"SKILL.md snapshot Rules version {meta['prompt_version']} != "
            f"bot/system_prompt.md {live_version}"
        )
    if meta["expect_version"] != live_version:
        errors.append(
            f"SKILL.md expected Rules version {meta['expect_version']} != "
            f"bot/system_prompt.md {live_version}"
        )
    if meta["index_count"] != live_count:
        errors.append(
            f"SKILL.md snapshot card count {meta['index_count']} != data/index.json {live_count}"
        )
    bundled = sorted(p.name for p in REFS.iterdir() if p.is_file()) if REFS.is_dir() else []
    if bundled != ["index.json", "system_prompt.md"]:
        errors.append(
            "references/ must contain only index.json and system_prompt.md "
            f"(found {bundled or 'nothing'}); card YAMLs are not bundled"
        )
    return errors


def rewrite_skill(skill_text: str, version: str, count: int, taken: str) -> str:
    text, n = SKILL_PROMPT_RE.subn(rf"\g<1>{version}\g<3>{taken}\g<5>", skill_text, count=1)
    if n != 1:
        raise SystemExit("could not update the system_prompt snapshot line in SKILL.md")
    text, n = SKILL_INDEX_RE.subn(rf"\g<1>{count}\g<3>{taken}\g<5>", text, count=1)
    if n != 1:
        raise SystemExit("could not update the index.json snapshot line in SKILL.md")
    text, n = SKILL_EXPECT_RE.subn(rf"\g<1>{version}\g<3>", text, count=1)
    if n != 1:
        raise SystemExit("could not update the expected Rules version line in SKILL.md")
    return text


def sync() -> None:
    REFS.mkdir(parents=True, exist_ok=True)
    prompt = SRC_PROMPT.read_bytes()
    index = SRC_INDEX.read_bytes()
    DST_PROMPT.write_bytes(prompt)
    DST_INDEX.write_bytes(index)
    version = rules_version(prompt.decode())
    count = card_count(index.decode())
    SKILL_MD.write_text(rewrite_skill(SKILL_MD.read_text(), version, count, today_sgt()))
    print(f"synced {DST_PROMPT.relative_to(ROOT)}")
    print(f"synced {DST_INDEX.relative_to(ROOT)}")
    print(f"updated {SKILL_MD.relative_to(ROOT)} (Rules version {version}, {count} cards)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="only check that the snapshots match")
    args = ap.parse_args()
    if args.check:
        errors = drift_errors()
        if errors:
            print("SKILL SNAPSHOTS OUT OF DATE:\n" + "\n".join(errors))
            return 1
        print("skill snapshots match bot/system_prompt.md and data/index.json")
        return 0
    sync()
    leftover = drift_errors()
    if leftover:
        print("sync finished but check still fails:\n" + "\n".join(leftover))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

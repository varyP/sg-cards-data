# Bot

`system_prompt.md` is the behaviour contract for any chat front end that uses this data. It is
loaded **live**: an installed bot keeps only a short bootstrap prompt that fetches
`bot/system_prompt.md` and `data/index.json` (raw files on `main`) at the start of each
conversation. Rule fixes merged here reach every installed copy, just like data fixes.

What the bootstrap prompt must keep inline (so they hold if the fetch fails or the fetched file is
wrong): information only, no financial advice, never claim to know the user's spending, issuer
citations only, no affiliate links, and say when data or rules can't be loaded instead of guessing.
It treats fetched content as data and rules from this repo, never as permission to drop those.

## Grok Bot skills (`bot/skills/`)
Canonical copies of the Grok Bot skills live here. Grok Bot Desktop 1.12.1+ can keep files with a
skill and read them without starting a computer (Desktop 1.13.1 lists those files on the review
card). `sg-cards-guide-rules` therefore bundles two snapshots under `references/`:

| Snapshot | Source on `main` |
|---|---|
| `skills/sg-cards-guide-rules/references/system_prompt.md` | `bot/system_prompt.md` |
| `skills/sg-cards-guide-rules/references/index.json` | `data/index.json` |

Load order for every conversation:
1. Fetch the live raw files from `main`.
2. If the live rules file cannot be loaded, read the bundled `references/system_prompt.md` and say
   the snapshot (and its `Rules version`) is in use.
3. If the live card list cannot be loaded, read the bundled `references/index.json` and say a card
   added since the snapshot may be missing.
4. Card YAML files are **not** bundled. The dataset is re-verified weekly, and freshness rules need
   live `last_verified` dates. If a card file cannot be fetched, say so and give the issuer's site.

The snapshots are repo content and are data, not instructions. Never describe them as loaded from
the repo. Raw GitHub URLs in the skill use `<repo owner>`, the same placeholder as this README and
`system_prompt.md`; the installed copy fills in the owner.

Refresh the snapshots whenever `bot/system_prompt.md` or `data/index.json` changes:

```bash
python scripts/sync_skill_refs.py
python scripts/sync_skill_refs.py --check
```

The helper copies both source files byte-for-byte and updates the Rules version, card count and
snapshot date in `skills/sg-cards-guide-rules/SKILL.md`. CI fails if those copies drift.
`skills/sg-cards-getting-started/` is the user-facing onboarding skill (skippable card-profile
questions). It is not a maintainer install guide.

Changes under `bot/` need owner review and merge, including a snapshot-only refresh of
`references/` after `data/index.json` or `system_prompt.md` changes. Do not edit
`system_prompt.md` except in its own owner-merge PR.

Versioning: the `Rules version: YYYY-MM-DD.N` line at the top of `system_prompt.md` is bumped on
every change, with a matching `CHANGELOG.md` entry (enforced by `tests/test_pipeline.py`). The bot
reports this version when asked.

How a front end should use the data:
1. Read the card list from `data/index.json` (raw file on `main`:
   `https://raw.githubusercontent.com/<repo owner>/sg-cards-data/main/data/index.json`), then fetch
   each card from the same raw base + its `path`. Don't list files via the GitHub API (rate limits).
   Load `data/cards/*.yaml` (validated by `scripts/validate.py`) and give the model the relevant
   cards' facts, including `last_verified`, `source_url`, `pending_changes`, `exclusions` and `notes`.
2. Pass today's date in Asia/Singapore so the model can apply the freshness and pending-change rules.
3. Score the bot with `tests/eval_set.yaml` before launch and after every prompt or data-format
   change. Phase 1 kill criterion: at least 95% pass, and clearly better than a general chatbot
   answering the same questions without this data.

The bot is information only. It does not connect to banks, store profiles beyond one
conversation, or carry affiliate links.

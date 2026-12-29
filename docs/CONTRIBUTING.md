# Contributing to Debug the Lab

Thank you for helping grow this GWiST × Plaksha mini-game!

## Adding or Editing Puzzles

1. Edit `PUZZLES` in [`scripts/verify_puzzles.py`](../scripts/verify_puzzles.py).
2. Keep every snippet:
   - Short and scannable on a phone (3–11 lines, max ~46 characters per line where possible).
   - Give players enough context to reason about the result; avoid puzzles where a function has only one executable line and that line is the bug.
   - Valid Python 3 with **zero syntax errors**.
   - **1 unambiguous bug** for Labs 01–06, or **2 interacting bugs** for Lab 07 (Boss Lab) — verify that fixing only one Boss bug still fails the test case.
   - Encouraging and concise in its `hint` and `explanation`.
3. Run verification:
   ```bash
   python scripts/verify_puzzles.py
   ```
4. Rebuild and audit the single-file HTML:
   ```bash
   python scripts/build_html.py
   python scripts/audit_html.py
   ```
5. Playtest on a narrow viewport (~375px wide) — ideally hand the puzzle to someone who didn't write it and confirm they agree the buggy line is fair!

## Changing Brand Colors or the Club Website Link

For quick edits without Python, edit `GAME_DATA.theme` or `GAME_DATA.club.websiteUrl` directly inside `index.html`.  
If you plan to rebuild `index.html` with `scripts/build_html.py` later, mirror the same change inside `GAME_DATA` in `scripts/build_html.py` so future rebuilds keep it!

## Pull Request Checklist
- [ ] `python scripts/verify_puzzles.py` reports `Errors: 0`
- [ ] `python scripts/audit_html.py` passes with zero external URLs and zero JS syntax errors
- [ ] Tested on mobile or narrow DevTools viewport
- [ ] `docs/PUZZLES.md` updated if puzzles were added/changed

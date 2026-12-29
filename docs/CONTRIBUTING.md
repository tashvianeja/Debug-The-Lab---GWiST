# Adding or editing puzzles

Puzzles live in `scripts/verify_puzzles.py` and `scripts/verify_set_b.py` to `verify_set_f.py`. Add new ones to set F, which has the shortest format and also holds bluffs. Each file runs its own puzzles to prove the listed outputs are real. Don't edit `js/puzzles.js` or `docs/PUZZLES.md`, because the build overwrites them.

1. Edit or add a puzzle in one of those files.
2. Run that file, for example `python scripts/verify_set_b.py`. It should report 0 errors.
3. Run `python scripts/build_puzzles.py`.
4. Run `python scripts/audit_html.py`. It should end with `AUDIT PASSED`.
5. Play the puzzle on a phone or a 375px wide window.

In sets A to E, each buggy puzzle also needs a line in `scripts/incidents.txt`: one short, funny sentence about what would go wrong in real life. It has to work under both "Incident prevented" and "Incident caused".

## Bluff rounds

Snippets with no bug live in `scripts/verify_clean.py` and at the end of set F, along with their incident reports. Give each one extra checks, including an edge case, because players will be told it is correct. Changing any puzzle list can change that day's Daily sprint.

## Retired puzzles

`scripts/retired.txt` lists 63 puzzles left out because another one has almost the same code under a different name. Delete a line and rebuild to bring one back.

## What makes a fair puzzle

- 3 to 11 lines, about 46 characters wide at most.
- One bug, or two in the boss lab. Fixing only one boss bug must still give the wrong answer.
- Only one line can reasonably be called wrong. If two lines are swapped, a player could blame either.
- The title doesn't name the bug. "Goldfish Total" is fine, "Off by One" is not.
- `fixed` holds the corrected line for each line number. The game shows it as the fix.

# Puzzle Catalog — Debug the Lab (42 Verified Puzzles)

All 42 snippets are valid Python 3 with **zero syntax errors**. Every puzzle in Labs 01–06 has **exactly 1 buggy line**; every puzzle in Lab 07 (**Boss Lab**) has **exactly 2 interacting buggy lines** (2-tap mechanic).

All outputs are verified programmatically by running [`scripts/verify_puzzles.py`](../scripts/verify_puzzles.py).

---

## Lab 01 · Basics (6 puzzles)
| ID | Title | Concept | Buggy Line(s) | Actual | Expected |
|---|---|---|---|---|---|
| `basics-1` | The Short Sum | Off-by-one | 3 | `10` | `15` |
| `basics-2` | Zeroed Out | Wrong initialisation | 2 | `0` | `24` |
| `basics-3` | Even Check | Wrong operator | 2 | `False` | `True` |
| `basics-4` | Flipped Score | Swapped variables | 2 | `125` | `80` |
| `basics-5` | Half-Baked Average | Operator precedence | 2 | `20.0` | `15.0` |
| `basics-6` | Shy Champion | Wrong comparison | 4 | `2` | `9` |

## Lab 02 · Conditions (6 puzzles)
| ID | Title | Concept | Buggy Line(s) | Actual | Expected |
|---|---|---|---|---|---|
| `cond-1` | Too Welcoming Gate | `and` / `or` mix-up | 3 | `True` | `False` |
| `cond-2` | Backwards Library | Inverted condition | 2 | `False` | `True` |
| `cond-3` | Unreachable A | Branch ordering | 2 | `'C'` | `'A'` |
| `cond-4` | Twelfth Birthday | Missing edge case | 2 | `200` | `100` |
| `cond-5` | Every Day Is a Weekday | De Morgan's trap | 2 | `True` | `False` |
| `cond-6` | Stolen Medal | `if` vs `elif` | 5 | `'Silver'` | `'Gold'` |

## Lab 03 · Loops (6 puzzles)
| ID | Title | Concept | Buggy Line(s) | Actual | Expected |
|---|---|---|---|---|---|
| `loops-1` | Short-Term Memory | Accumulator reset | 3 | `1` | `2` |
| `loops-2` | Hasty Verdict | Early return | 5 | `True` | `False` |
| `loops-3` | Runaway Rocket | Infinite loop | 5 | Infinite loop | `[3, 2, 1]` |
| `loops-4` | Shifting Seats | Mutating while looping | 4 | `[4]` | `[]` |
| `loops-5` | First Not Last | Premature `break` | 6 | `0` | `2` |
| `loops-6` | Snowballing Rows | Stale outer accumulator | 3 | `[3, 10]` | `[3, 7]` |

## Lab 04 · Strings & Data Structures (6 puzzles)
| ID | Title | Concept | Buggy Line(s) | Actual | Expected |
|---|---|---|---|---|---|
| `str-1` | Clipped Prefix | Slice end bound | 2 | `'Pl'` | `'Pla'` |
| `str-2` | Quiet Capitals | Case sensitivity | 4 | `2` | `3` |
| `str-3` | Stuck Tally | Dict overwrite | 4 | `{'a': 1, 'b': 1}` | `{'a': 2, 'b': 1}` |
| `str-4` | Box Inside a Box | `append` vs `extend` | 3 | `[1, 2, [3, 4]]` | `[1, 2, 3, 4]` |
| `str-5` | Stubborn Spaces | String immutability | 2 | `'  Gwist  '` | `'Gwist'` |
| `str-6` | Lone Survivor | Group overwrite | 5 | `{2: ['ai'], 3: ['lab']}` | `{2: ['hi', 'ai'], 3: ['lab']}` |

## Lab 05 · Algorithms (6 puzzles)
| ID | Title | Concept | Buggy Line(s) | Actual | Expected |
|---|---|---|---|---|---|
| `algo-1` | Missed the Last Door | Binary search bounds | 3 | `-1` | `3` |
| `algo-2` | Upside-Down Pass | Sorting comparator | 4 | `[5, 4, 1]` | `[1, 4, 5]` |
| `algo-3` | Collapsing Tower | Recursion base case | 3 | `0` | `24` |
| `algo-4` | Twin Shadows | Copy vs reference | 2 | `(['a', 'b', 'new'], ['a', 'b', 'new'])` | `(['a', 'b'], ['a', 'b', 'new'])` |
| `algo-5` | Left Behind | Merge leftovers | 9 | `[1, 2, 3, 4]` | `[1, 2, 3, 4, 5]` |
| `algo-6` | Forgotten Runner-Up | State update bug | 5 | `(3, 3)` | `(3, 7)` |

## Lab 06 · Numbers & ML (6 puzzles)
| ID | Title | Concept | Buggy Line(s) | Actual | Expected |
|---|---|---|---|---|---|
| `ml-1` | Diluted Mean | Wrong denominator | 3 | `3.33` | `5.0` |
| `ml-2` | Flattened Feature | Integer division | 2 | `0` | `0.75` |
| `ml-3` | Climbing the Loss Hill | Gradient descent sign | 3 | `2.4` | `1.6` |
| `ml-4` | Peeking at the Test Set | Data leakage | 2 | `([-33.33, -31.33], [64.67])` | `([-1.0, 1.0], [97.0])` |
| `ml-5` | Vanishing Errors | MSE missing square | 2 | `0.0` | `4.0` |
| `ml-6` | Precision or Recall? | Metric denominator | 2 | `0.75` | `0.6` |

## Lab 07 · Boss Lab (6 puzzles, 2 interacting bugs each)
| ID | Title | Concepts | Buggy Lines | Actual | Expected |
|---|---|---|---|---|---|
| `boss-1` | Double-Trimmed Mean | Unsorted slice + wrong denom | 2, 4 | `25.25` | `15.0` |
| `boss-2` | Sabotaged Leaderboard | Sort order + off-by-one slice | 2, 3 | `[40]` | `[95, 88]` |
| `boss-3` | Runaway Trainer | Unscaled grad + flipped sign | 2, 3 | `3.6` | `1.2` |
| `boss-4` | Haunted Grid | Shared row refs + loop bound | 2, 3 | `[[1, 1, 0], [1, 1, 0], [1, 1, 0]]` | `[[1, 0, 0], [0, 1, 0], [0, 0, 1]]` |
| `boss-5` | Chaotic Checkout | Boundary `>` + discount factor | 3, 4 | `100` | `80.0` |
| `boss-6` | Final Boss: Odd Fibonacci | Wrong base case + recurrence | 3, 6 | `6` | `5` |

---

## Near-Miss Nudges

A few puzzles also include helpful `nearMiss` feedback when a player taps a closely related line (for example, tapping `elif score >= 90:` in `cond-3` explains that it never runs because line 2 already caught `95`).

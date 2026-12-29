# Puzzle list

Spoilers: this lists the answer to all 245 puzzles. `scripts/build_puzzles.py` generates it.

## Basics

| ID | Title | Bug | Line | Actual | Expected |
|---|---|---|---|---|---|
| `basics-1` | The Short Sum | Off-by-one | 3 | `10` | `15` |
| `basics-2` | Zeroed Out | Wrong initialisation | 2 | `0` | `24` |
| `basics-3` | Even Check | Wrong operator | 2 | `False` | `True` |
| `basics-4` | Flipped Score | Swapped variables | 2 | `125` | `80` |
| `basics-5` | Half-Baked Average | Operator precedence | 2 | `20.0` | `15.0` |
| `basics-6` | Shy Champion | Wrong comparison | 4 | `2` | `9` |
| `b-basics-1` | Double Trouble Counter | Off-by-one | 3 | `[4, 3, 2]` | `[4, 3, 2, 1]` |
| `b-basics-2` | Wrong Floor | Wrong initialisation | 2 | `0` | `7` |
| `b-basics-3` | Power Trip | Wrong operator | 2 | `10` | `25` |
| `b-basics-4` | Backwards Change | Swapped variables | 2 | `-35` | `35` |
| `b-basics-5` | Chilly Conversion | Operator precedence | 2 | `50.2` | `20.0` |
| `b-basics-6` | Goldfish Total | Wrong assignment | 5 | `6` | `12` |
| `c-basics-1` | Missed Index | Off-by-one | 3 | `[0, 1, 4]` | `[1, 4, 9]` |
| `c-basics-2` | Inflated Count | Wrong initialisation | 2 | `3` | `2` |
| `c-basics-3` | Rounded Too Early | Wrong operator | 2 | `3` | `3.5` |
| `c-basics-4` | Speed Trap | Swapped variables | 2 | `0.02` | `60.0` |
| `c-basics-5` | Perimeter Trap | Operator precedence | 2 | `11` | `16` |
| `c-basics-6` | Tax Refund | Wrong operator | 3 | `82.0` | `118.0` |
| `d-basics-1` | Short Shelf | Off-by-one | 3 | `[10, 20]` | `[10, 20, 30]` |
| `d-basics-2` | Extra Dollar Start | Wrong initialisation | 2 | `50` | `40` |
| `d-basics-3` | High Five | Wrong operator | 3 | `False` | `True` |
| `d-basics-4` | Heavy Metal | Swapped variables | 4 | `0.2` | `5.0` |
| `d-basics-5` | Mean Machine | Operator precedence | 4 | `12.0` | `6.0` |
| `d-basics-6` | Losing Score | Wrong operator | 4 | `50` | `15` |
| `e-basics-1` | Short Countdown | Off-by-one | 4 | `[2, 4, 6]` | `[2, 4, 6, 8]` |
| `e-basics-2` | Zero Factor | Wrong initialisation | 2 | `0` | `27` |
| `e-basics-3` | Divisible by 3 Check | Wrong operator | 3 | `False` | `True` |
| `e-basics-4` | Tip Jar | Swapped variables | 4 | `800.0` | `12.5` |
| `e-basics-5` | Heat Check | Operator precedence | 4 | `57.6` | `32.0` |
| `e-basics-6` | Last One Wins | Wrong assignment | 5 | `4` | `7` |
| `ok-basics-1` | Even Steven | None, bluff: range() stop value | Ship it | `[0, 2, 4]` | `[0, 2, 4]` |
| `ok-basics-2` | Last Digit | None, bluff: % instead of // | Ship it | `2` | `2` |
| `ok-basics-3` | Box Office | None, bluff: // in a money function | Ship it | `(3, 2)` | `(3, 2)` |
| `ok-basics-4` | Cold Start | None, bluff: Starts from nums[0] | Ship it | `-9` | `-9` |
| `ok-basics-5` | Clock Math | None, bluff: Precedence of * and + | Ship it | `135` | `135` |

## Conditions

| ID | Title | Bug | Line | Actual | Expected |
|---|---|---|---|---|---|
| `cond-1` | Too Welcoming Gate | and / or mix-up | 3 | `True` | `False` |
| `cond-2` | Backwards Library | Inverted condition | 2 | `False` | `True` |
| `cond-3` | Unreachable A | Branch ordering | 2 | `'C'` | `'A'` |
| `cond-4` | Twelfth Birthday | Missing edge case | 2 | `200` | `100` |
| `cond-5` | Every Day Is a Weekday | De Morgan's trap | 2 | `True` | `False` |
| `cond-6` | Stolen Medal | if vs elif | 5 | `'Silver'` | `'Gold'` |
| `b-cond-1` | Strict Entry | and / or mix-up | 2 | `False` | `True` |
| `b-cond-2` | Closed Doors | Inverted condition | 3 | `False` | `True` |
| `b-cond-3` | Fizz Without Buzz | Branch ordering | 2 | `'Fizz'` | `'FizzBuzz'` |
| `b-cond-4` | Zero Degree Day | Missing edge case | 2 | `'liquid'` | `'solid'` |
| `b-cond-5` | Half-Checked Password | Chained comparison | 2 | `False` | `True` |
| `b-cond-6` | Double Discount | if vs elif | 5 | `25` | `0` |
| `c-cond-1` | Both or Either | and / or mix-up | 2 | `True` | `False` |
| `c-cond-2` | Flipped Flag | Inverted condition | 2 | `True` | `False` |
| `c-cond-3` | Overshadowed Discount | Branch ordering | 2 | `10` | `25` |
| `c-cond-4` | Exact Pass Mark | Missing edge case | 2 | `'retry'` | `'pass'` |
| `c-cond-5` | Year 1900 | Missing edge case | 2 | `True` | `False` |
| `c-cond-6` | Overwritten Label | if vs elif | 5 | `'mild'` | `'hot'` |
| `d-cond-1` | Weekend Check | and / or mix-up | 2 | `False` | `True` |
| `d-cond-2` | Reversed Lock | Inverted condition | 2 | `True` | `False` |
| `d-cond-3` | Hidden Premium | Branch ordering | 2 | `'starter'` | `'annual'` |
| `d-cond-4` | Free Age Limit | Missing edge case | 2 | `150` | `0` |
| `d-cond-5` | Always Positive | Zero edge case | 2 | `'positive'` | `'zero'` |
| `d-cond-6` | Clobbered Status | if vs elif | 5 | `'ok'` | `'full'` |
| `e-cond-1` | Out of Bounds Gate | and / or mix-up | 2 | `False` | `True` |
| `e-cond-2` | Backward Alert | Inverted condition | 2 | `False` | `True` |
| `e-cond-3` | Blocked Gold | Branch ordering | 2 | `'bronze'` | `'gold'` |
| `e-cond-4` | Adult Cutoff | Missing edge case | 2 | `False` | `True` |
| `e-cond-5` | Always Rejected | De Morgan's trap | 2 | `True` | `False` |
| `e-cond-6` | Lost Tier | if vs elif | 5 | `'mid'` | `'pro'` |
| `ok-conditions-1` | Night Shift | None, bluff: or with a time range | Ship it | `True` | `True` |
| `ok-conditions-2` | Entry Pass | None, bluff: not on both sides | Ship it | `False` | `False` |
| `ok-conditions-3` | Grade Ladder | None, bluff: Order of the branches | Ship it | `'A'` | `'A'` |
| `ok-conditions-4` | Leap of Faith | None, bluff: Mixed and / or | Ship it | `False` | `False` |
| `ok-conditions-5` | Free Ride | None, bluff: Two separate ifs | Ship it | `20` | `20` |

## Loops

| ID | Title | Bug | Line | Actual | Expected |
|---|---|---|---|---|---|
| `loops-1` | Short-Term Memory | Accumulator reset | 3 | `1` | `2` |
| `loops-2` | Hasty Verdict | Early return | 5 | `True` | `False` |
| `loops-3` | Runaway Rocket | Infinite loop | 5 | `Infinite loop (3, 4, 5, ...)` | `[3, 2, 1]` |
| `loops-4` | Shifting Seats | Mutating while looping | 4 | `[4]` | `[]` |
| `loops-5` | First Not Last | Premature break | 6 | `0` | `2` |
| `loops-6` | Snowballing Rows | Stale outer accumulator | 3 | `[3, 10]` | `[3, 7]` |
| `b-loops-1` | Forgotten Longest | Accumulator reset | 3 | `2` | `8` |
| `b-loops-2` | Impatient Search | Early return | 5 | `False` | `True` |
| `b-loops-3` | Stuck Elevator | Infinite loop | 4 | `Infinite loop (stuck at 0)` | `3` |
| `b-loops-4` | Skipped Zeros | Mutating while looping | 4 | `[0, 1]` | `[1]` |
| `b-loops-5` | One-Shot Sum | Premature break | 6 | `3` | `8` |
| `b-loops-6` | Echoing Totals | Stale outer list | 3 | `[[2, 4, 6], [2, 4, 6]]` | `[[2, 4], [6]]` |
| `c-loops-1` | Shrinking Factorial | Accumulator reset | 3 | `4` | `24` |
| `c-loops-2` | Premature Match | Early return | 6 | `1` | `2` |
| `c-loops-3` | Unending Halves | Infinite loop | 4 | `Infinite loop (x keeps doubling)` | `3` |
| `c-loops-4` | Skipped Negatives | Mutating while looping | 4 | `[-2, 3]` | `[3]` |
| `c-loops-5` | Almost There | Loop bound | 3 | `9` | `15` |
| `c-loops-6` | Carried Count | Stale outer counter | 3 | `[1, 2]` | `[1, 1]` |
| `d-loops-1` | Wiped Tally | Accumulator reset | 3 | `1` | `3` |
| `d-loops-2` | First Item Only | Early return | 5 | `False` | `True` |
| `d-loops-3` | Frozen Counter | Infinite loop | 4 | `Infinite loop (i goes negative)` | `4` |
| `d-loops-4` | Skipped Odds | Mutating while looping | 4 | `[3, 2]` | `[2]` |
| `d-loops-5` | Stopped Too Soon | Premature break | 6 | `[12]` | `[12, 20]` |
| `d-loops-6` | Running Group Sum | Stale outer accumulator | 3 | `[5, 9]` | `[5, 4]` |
| `e-loops-1` | Forgotten Matches | Accumulator reset | 3 | `1` | `2` |
| `e-loops-2` | Quits on First Pass | Early return | 5 | `True` | `False` |
| `e-loops-3` | Stuck on Ten | Infinite loop | 3 | `Infinite loop (n keeps growing)` | `1` |
| `e-loops-4` | Missed Short Words | Mutating while looping | 4 | `['hi', 'lab']` | `['lab']` |
| `e-loops-5` | Stopped at First Hit | Premature break | 6 | `2` | `8` |
| `e-loops-6` | Growing Max | Stale outer variable | 3 | `[9, 9]` | `[9, 4]` |
| `ok-loops-1` | First Responder | None, bluff: return inside the loop | Ship it | `-2` | `-2` |
| `ok-loops-2` | Fresh Page | None, bluff: Reset inside the loop | Ship it | `[3, 5]` | `[3, 5]` |
| `ok-loops-3` | Half Life | None, bluff: while loop that shrinks | Ship it | `3` | `3` |
| `ok-loops-4` | Copycat | None, bluff: Removing while looping | Ship it | `[1]` | `[1]` |
| `ok-loops-5` | Pair Up | None, bluff: len(nums) - 1 | Ship it | `2` | `2` |

## Strings and data

| ID | Title | Bug | Line | Actual | Expected |
|---|---|---|---|---|---|
| `str-1` | Clipped Prefix | Slice end bound | 2 | `'Pl'` | `'Pla'` |
| `str-2` | Quiet Capitals | Case sensitivity | 4 | `2` | `3` |
| `str-3` | Stuck Tally | Dict overwrite | 4 | `{'a': 1, 'b': 1}` | `{'a': 2, 'b': 1}` |
| `str-4` | Box Inside a Box | append vs extend | 3 | `[1, 2, [3, 4]]` | `[1, 2, 3, 4]` |
| `str-5` | Stubborn Spaces | String immutability | 2 | `'  Gwist  '` | `'Gwist'` |
| `str-6` | Lone Survivor | Group overwrite | 5 | `{2: ['ai'], 3: ['lab']}` | `{2: ['hi', 'ai'], 3: ['lab']}` |
| `b-str-1` | Missing Tail | Negative slice bound | 2 | `'d'` | `'de'` |
| `b-str-2` | Shouted Match | Case sensitivity | 2 | `False` | `True` |
| `b-str-3` | Clobbered Key | Dict overwrite | 4 | `{'Asha': 5}` | `{'Asha': 15}` |
| `b-str-4` | Split Characters | extend vs append | 3 | `['hi', 'l', 'a', 'b']` | `['hi', 'lab']` |
| `b-str-5` | Ghost Replace | String immutability | 2 | `'lab notes'` | `'lab-notes'` |
| `b-str-6` | Lost Duplicates | Unique set vs list | 2 | `2` | `3` |
| `c-str-1` | Forwards Slice | Slice step | 2 | `'stem'` | `'mets'` |
| `c-str-2` | Strict Extension | Case sensitivity | 4 | `False` | `True` |
| `c-str-3` | Word Sizer | Dict overwrite | 4 | `{2: 'py', 3: 'lab'}` | `{2: ['go', 'py'], 3: ['lab']}` |
| `c-str-4` | String Theory | join separator | 2 | `'hellolab'` | `'hello lab'` |
| `c-str-5` | Unchanged Upper | String immutability | 2 | `'gwist'` | `'GWIST'` |
| `c-str-6` | Piggy Bank | Dict iteration | 3 | `3` | `30` |
| `d-str-1` | Every Other Missed | Slice step | 3 | `'abcdef'` | `'ace'` |
| `d-str-2` | Capitalized Check | Case sensitivity | 5 | `False` | `True` |
| `d-str-3` | Echo Chamber | Dict overwrite | 4 | `{'lab': 1, 'bug': 1}` | `{'lab': 2, 'bug': 1}` |
| `d-str-4` | Nesting Dolls | append vs extend | 3 | `['py', ['ml', 'ai']]` | `['py', 'ml', 'ai']` |
| `d-str-5` | Untrimmed Email | String immutability | 2 | `'  A@B.EDU  '` | `'a@b.edu'` |
| `d-str-6` | Column Trouble | Wrong delimiter | 3 | `['a,b,c']` | `['a', 'b', 'c']` |
| `e-str-1` | Monogram | Slice bound | 3 | `'G'` | `'GW'` |
| `e-str-2` | Letter Radar | Case sensitivity | 2 | `False` | `True` |
| `e-str-3` | Flat Count | Dict overwrite | 4 | `{'A': 1, 'B': 1}` | `{'A': 2, 'B': 1}` |
| `e-str-4` | Exploded String | extend vs append | 3 | `['bag', 'c', 'a', 'p']` | `['bag', 'cap']` |
| `e-str-5` | Sticky Hashtag | String immutability | 2 | `'#stem'` | `'stem'` |
| `e-str-6` | Paper Chain | join separator | 2 | `'lab-set-e'` | `'lab/set-e'` |
| `ok-strings-1` | Tail End | None, bluff: Negative slice | Ship it | `'ics'` | `'ics'` |
| `ok-strings-2` | Head Count | None, bluff: get() with a default | Ship it | `{'hi': 2, 'yo': 1}` | `{'hi': 2, 'yo': 1}` |
| `ok-strings-3` | Tidy Tag | None, bluff: Chained string calls | Ship it | `'#lab-day'` | `'#lab-day'` |
| `ok-strings-4` | Mirror Mirror | None, bluff: Step of -1 | Ship it | `True` | `True` |
| `ok-strings-5` | Full Basket | None, bluff: += with a list | Ship it | `['pen', 'ink', 'pad']` | `['pen', 'ink', 'pad']` |

## Algorithms

| ID | Title | Bug | Line | Actual | Expected |
|---|---|---|---|---|---|
| `algo-1` | Missed the Last Door | Binary search bounds | 3 | `-1` | `3` |
| `algo-2` | Upside-Down Pass | Sorting comparator | 4 | `[5, 4, 1]` | `[1, 4, 5]` |
| `algo-3` | Collapsing Tower | Recursion base case | 3 | `0` | `24` |
| `algo-4` | Twin Shadows | Copy vs reference | 2 | `(['a', 'b', 'new'], ['a', 'b', 'new'])` | `(['a', 'b'], ['a', 'b', 'new'])` |
| `algo-5` | Left Behind | Merge leftovers | 9 | `[1, 2, 3, 4]` | `[1, 2, 3, 4, 5]` |
| `algo-6` | Forgotten Runner-Up | State update bug | 5 | `(3, 3)` | `(3, 7)` |
| `b-algo-1` | Wrong Half | Binary search direction | 8 | `-1` | `3` |
| `b-algo-2` | Mutated Original | In-place sort side effect | 2 | `(7, [3, 7, 9])` | `(7, [9, 3, 7])` |
| `b-algo-3` | Zero Sum Recursion | Recursion base case | 3 | `7` | `6` |
| `b-algo-4` | Shared Counter | Copy vs reference | 2 | `(85, 85)` | `(80, 85)` |
| `b-algo-5` | One Step Short | Two-pointer bound | 7 | `IndexError (r moves right past end)` | `True` |
| `b-algo-6` | Halfway Swap | Swap clobber | 4 | `(8, 8)` | `(8, 3)` |
| `c-algo-1` | Short Midpoint | Binary search midpoint | 4 | `Infinite loop (mid stays at 0)` | `3` |
| `c-algo-2` | Top Score Last | Sort direction | 2 | `55` | `92` |
| `c-algo-3` | Double Count Base | Recursion base case | 3 | `11` | `10` |
| `c-algo-4` | Aliased Matrix | Copy vs reference | 2 | `[[0, 1], [0, 1]]` | `[[0, 1], [0, 0]]` |
| `c-algo-5` | Missed Duplicate | Linear scan condition | 3 | `True` | `False` |
| `c-algo-6` | Where's the Winner | Value vs index | 5 | `IndexError (best_i became 9)` | `1` |
| `d-algo-1` | Front Door | Binary search bound | 2 | `-1` | `0` |
| `d-algo-2` | Reversed Median | Sorting missing | 3 | `1` | `5` |
| `d-algo-3` | Bad List Sum Base | Recursion base case | 3 | `3` | `2` |
| `d-algo-4` | Leaked Backup | Copy vs reference | 2 | `([1, 2], [1, 2])` | `([1, 2, 3], [1, 2])` |
| `d-algo-5` | Headcount | Scan range | 3 | `1` | `2` |
| `d-algo-6` | Lost Max Key | Comparison direction | 4 | `'ai'` | `'robotics'` |
| `e-algo-1` | Nobody Home | Binary search bound | 2 | `-1` | `3` |
| `e-algo-2` | Silver Medal | Sort direction | 2 | `20` | `30` |
| `e-algo-3` | Extra Step Base | Recursion base case | 3 | `[2, 1, 0]` | `[2, 1]` |
| `e-algo-4` | Twin Dictionaries | Copy vs reference | 2 | `(21, 21)` | `(20, 21)` |
| `e-algo-5` | Odd Couple | Two-pointer check | 3 | `True` | `False` |
| `e-algo-6` | Unupdated Best | Comparison direction | 4 | `8` | `2` |
| `ok-algorithms-1` | Phone Book | None, bluff: hi = len(nums) - 1 | Ship it | `3` | `3` |
| `ok-algorithms-2` | Podium | None, bluff: Index 1 after sorting | Ship it | `70` | `70` |
| `ok-algorithms-3` | Nesting Instinct | None, bluff: Recursion ending at 0 | Ship it | `10` | `10` |
| `ok-algorithms-4` | Trading Places | None, bluff: Swap on one line | Ship it | `[1, 4, 5]` | `[1, 4, 5]` |
| `ok-algorithms-5` | Close Encounter | None, bluff: lo < hi | Ship it | `False` | `False` |

## Numbers and ML

| ID | Title | Bug | Line | Actual | Expected |
|---|---|---|---|---|---|
| `ml-1` | Diluted Mean | Wrong denominator | 3 | `3.33` | `5.0` |
| `ml-2` | Flattened Feature | Integer division | 2 | `0` | `0.75` |
| `ml-3` | Climbing the Loss Hill | Gradient descent sign | 3 | `2.4` | `1.6` |
| `ml-4` | Peeking at the Test Set | Data leakage | 2 | `([-33.33, -31.33], [64.67])` | `([-1.0, 1.0], [97.0])` |
| `ml-5` | Vanishing Errors | MSE missing square | 2 | `0.0` | `4.0` |
| `ml-6` | Precision or Recall? | Metric denominator | 2 | `0.75` | `0.6` |
| `b-ml-1` | Inflated Accuracy | Wrong denominator | 2 | `4.0` | `0.8` |
| `b-ml-2` | Chopped Probability | Integer division | 2 | `0` | `0.6` |
| `b-ml-3` | Giant Leap | Missing learning rate | 2 | `-4.0` | `0.5` |
| `b-ml-4` | Familiar Faces | Data leakage | 3 | `([1, 2], [2, 3, 4])` | `([1, 2], [3, 4])` |
| `b-ml-5` | Too Good to Be True | MAE missing abs() | 2 | `0.0` | `3.0` |
| `b-ml-6` | Total Recall | Metric denominator | 2 | `0.6` | `0.75` |
| `c-ml-1` | Biased Variance | Wrong denominator | 4 | `2.67` | `4.0` |
| `c-ml-2` | Truncated Ratio | Integer division | 3 | `0` | `1.5` |
| `c-ml-3` | Uphill Battle | Gradient descent sign | 3 | `6.0` | `4.0` |
| `c-ml-4` | Answer Sheet | Data leakage | 3 | `35.33` | `3.0` |
| `c-ml-5` | Min-Max Range | Normalization formula | 3 | `0.25` | `0.5` |
| `c-ml-6` | Half-Normalized Softmax | Wrong denominator | 2 | `[0.33, 1.0]` | `[0.25, 0.75]` |
| `d-ml-1` | Wrong Class Mean | Wrong denominator | 3 | `2.5` | `5.0` |
| `d-ml-2` | Flatlined | Integer division | 3 | `0.0` | `0.25` |
| `d-ml-3` | Overshot Weight | Wrong sign | 2 | `3.5` | `2.5` |
| `d-ml-4` | Test Outlier Leak | Data leakage | 2 | `[-98, -96]` | `[-2, 0]` |
| `d-ml-5` | Error Pile-up | Missing divisor | 3 | `6` | `3.0` |
| `d-ml-6` | Flipped F1 Weight | Formula factor | 4 | `0.4` | `0.8` |
| `e-ml-1` | Diluted Recall | Wrong denominator | 3 | `4.0` | `0.8` |
| `e-ml-2` | Rounded Loss Weight | Integer division | 3 | `1` | `1.25` |
| `e-ml-3` | Lost on the Slope | Gradient descent sign | 3 | `1.4` | `0.6` |
| `e-ml-4` | Full-Dataset Mean | Data leakage | 3 | `48.0` | `3.0` |
| `e-ml-5` | Zero Loss Club | SSE missing square | 3 | `0` | `8` |
| `e-ml-6` | Long Odds | Wrong denominator | 3 | `0.25` | `0.2` |
| `ok-ml-1` | Average Joe | None, bluff: sum / len | Ship it | `1.67` | `1.67` |
| `ok-ml-2` | Downhill Run | None, bluff: Minus in the update | Ship it | `2.0` | `2.0` |
| `ok-ml-3` | Level Field | None, bluff: hi - lo below | Ship it | `0.25` | `0.25` |
| `ok-ml-4` | Train Only | None, bluff: Uses only part of the data | Ship it | `[-1.0, 1.0, 6.0]` | `[-1.0, 1.0, 6.0]` |
| `ok-ml-5` | Hit Rate | None, bluff: tp + fn below | Ship it | `0.75` | `0.75` |

## Boss lab

| ID | Title | Bug | Line | Actual | Expected |
|---|---|---|---|---|---|
| `boss-1` | Double-Trimmed Mean | 2 bugs: sort + denominator | 2, 4 | `25.25` | `15.0` |
| `boss-2` | Sabotaged Leaderboard | 2 bugs: sort order + slice | 2, 3 | `[40]` | `[95, 88]` |
| `boss-3` | Runaway Trainer | 2 bugs: unscaled grad + sign | 2, 3 | `3.6` | `1.2` |
| `boss-4` | Haunted Grid | 2 bugs: shared rows + bound | 2, 3 | `[[1, 1, 0], [1, 1, 0], [1, 1, 0]]` | `[[1, 0, 0], [0, 1, 0], [0, 0, 1]]` |
| `boss-5` | Chaotic Checkout | 2 bugs: boundary + percent | 3, 4 | `100` | `80.0` |
| `boss-6` | Final Boss: Odd Fibonacci | 2 bugs: base case + step | 3, 6 | `6` | `5` |
| `b-boss-1` | Double-Skewed Average | 2 bugs: filter + denom | 2, 3 | `23.33` | `60.0` |
| `b-boss-2` | Shrinking Basket | 2 bugs: loop reset + bound | 2, 3 | `20` | `60` |
| `b-boss-3` | Double-Backwards Step | 2 bugs: sign + missing lr | 2, 3 | `6.0` | `3.5` |
| `b-boss-4` | Leaky Normalization | 2 bugs: leakage + int div | 2, 3 | `[0, 0]` | `[0.5, 1.0]` |
| `b-boss-5` | Mangled Words | 2 bugs: immutability + case | 4, 5 | `1` | `2` |
| `b-boss-6` | Broken Power | 2 bugs: base case + op | 3, 4 | `6` | `8` |
| `c-boss-1` | Corrupted Scoreboard | 2 bugs: init + comparison | 2, 4 | `12` | `30` |
| `c-boss-2` | Twisted Filter | 2 bugs: operator + slice | 2, 3 | `[3]` | `[4, 6]` |
| `c-boss-3` | Drifting Loss | 2 bugs: missing square + denom | 2, 3 | `0.0` | `4.0` |
| `c-boss-4` | Miscounted Group | 2 bugs: case + overwrite | 4, 5 | `{'A': 1, 'a': 1}` | `{'a': 3}` |
| `c-boss-5` | Wrong Bonus Rule | 2 bugs: if/elif + op | 5, 7 | `108.0` | `144.0` |
| `c-boss-6` | Mirrored Min-Max | 2 bugs: leakage + formula | 2, 3 | `[0.0, 0.1]` | `[0.0, 1.0]` |
| `d-boss-1` | Offset Positive Mean | 2 bugs: filter + denom | 2, 3 | `2.5` | `5.0` |
| `d-boss-2` | Broken Reverse Slice | 2 bugs: step + bound | 2, 3 | `'l'` | `'al'` |
| `d-boss-3` | Reversed Discount | 2 bugs: op + boundary | 2, 3 | `50` | `45.0` |
| `d-boss-4` | Double-Skewed MAE | 2 bugs: missing abs + denom | 2, 3 | `0.0` | `2.0` |
| `d-boss-5` | Corrupt Word Tally | 2 bugs: immutability + overwrite | 4, 5 | `{'Py': 1, 'py': 1}` | `{'py': 2}` |
| `d-boss-6` | Runaway Step | 2 bugs: int div + sign | 2, 3 | `2.0` | `1.5` |
| `e-boss-1` | Twisted Top Score | 2 bugs: sort + slice | 2, 3 | `[10]` | `[40, 30]` |
| `e-boss-2` | Stuck Min-Max | 2 bugs: int div + formula | 3, 4 | `0` | `0.5` |
| `e-boss-3` | Drifting Loop Sum | 2 bugs: reset + bound | 2, 3 | `10` | `30` |
| `e-boss-4` | Split Case Tally | 2 bugs: case + overwrite | 4, 5 | `{'B': 1, 'b': 1}` | `{'b': 3}` |
| `e-boss-5` | Inflated Weight | 2 bugs: sign + unscaled grad | 2, 3 | `2.8` | `1.6` |
| `e-boss-6` | Bad Power Loop | 2 bugs: init + op | 2, 4 | `6` | `8` |
| `ok-boss-1` | Clean Sweep | None, bluff: Two filters in a row | Ship it | `60.0` | `60.0` |
| `ok-boss-2` | Diagonal Alley | None, bluff: Grid built with a loop | Ship it | `[[1, 0], [0, 1]]` | `[[1, 0], [0, 1]]` |
| `ok-boss-3` | Golden Spiral | None, bluff: Two base cases | Ship it | `8` | `8` |
| `ok-boss-4` | Coupon Season | None, bluff: >= with a discount | Ship it | `80.0` | `80.0` |
| `ok-boss-5` | Case Closed | None, bluff: lower() and get() | Ship it | `{'a': 2, 'b': 1}` | `{'a': 2, 'b': 1}` |

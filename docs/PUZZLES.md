# Puzzle list

Spoilers: this lists the answer to all 262 puzzles. `scripts/build_puzzles.py` generates it.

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
| `e-basics-5` | Heat Check | Operator precedence | 4 | `57.6` | `32.0` |
| `f-basics-1` | Split the Bill | Rounding too early | 2 | `13.2` | `13.75` |
| `f-basics-3` | Room Tour | Wrong unit | 3 | `1.2` | `2.0` |
| `f-basics-5` | Minus Touch | Extra minus sign | 5 | `9` | `-9` |
| `f-basics-6` | Round Trip | Missing factor | 4 | `600` | `1100` |
| `f-basics-7` | Clock Wrap | Missing % | 3 | `27` | `3` |
| `f-basics-9` | Middle Seat | Wrong midpoint | 3 | `5` | `15` |
| `f-basics-10` | Old Champion | Updated in the wrong order | 4 | `0` | `15` |
| `ok-basics-6` | Round Up | None, bluff: Strange + and - 1 | Ship it | `3` | `3` |
| `ok-basics-7` | Swap Shop | None, bluff: Swap with no spare variable | Ship it | `(2, 1)` | `(2, 1)` |
| `ok-basics-8` | Backwards Clock | None, bluff: % with a negative number | Ship it | `21` | `21` |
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
| `b-cond-5` | Half-Checked Password | Chained comparison | 2 | `False` | `True` |
| `b-cond-6` | Double Discount | if vs elif | 5 | `25` | `0` |
| `c-cond-2` | Flipped Flag | Inverted condition | 2 | `True` | `False` |
| `c-cond-4` | Exact Pass Mark | Missing edge case | 2 | `'retry'` | `'pass'` |
| `c-cond-5` | Year 1900 | Missing edge case | 2 | `True` | `False` |
| `d-cond-4` | Free Age Limit | Missing edge case | 2 | `150` | `0` |
| `e-cond-1` | Out of Bounds Gate | and / or mix-up | 2 | `False` | `True` |
| `f-cond-1` | Text Weights | Comparing text, not numbers | 2 | `'9'` | `'10'` |
| `f-cond-3` | Penny Off | Exact match on decimals | 3 | `False` | `True` |
| `f-cond-4` | Zero Hero | 0 treated as missing | 2 | `'absent'` | `'0'` |
| `f-cond-5` | Triangle Test | Missing check | 4 | `True` | `False` |
| `f-cond-6` | Traffic Light | Wrong default | 6 | `'go'` | `'stop'` |
| `f-cond-7` | Tie Breaker | Ties ignored | 2 | `'A'` | `'draw'` |
| `f-cond-9` | Seat Belt | Condition on the wrong thing | 2 | `True` | `False` |
| `ok-conditions-6` | Empty Handed | None, bluff: if with a bare list | Ship it | `None` | `None` |
| `ok-conditions-7` | In Between | None, bluff: Chained comparison | Ship it | `False` | `False` |
| `ok-conditions-8` | Opposite Day | None, bluff: != between two booleans | Ship it | `False` | `False` |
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
| `b-loops-5` | One-Shot Sum | Premature break | 6 | `3` | `8` |
| `c-loops-1` | Shrinking Factorial | Accumulator reset | 3 | `4` | `24` |
| `c-loops-2` | Premature Match | Early return | 6 | `1` | `2` |
| `c-loops-3` | Unending Halves | Infinite loop | 4 | `Infinite loop (x keeps doubling)` | `3` |
| `c-loops-5` | Almost There | Loop bound | 3 | `9` | `15` |
| `c-loops-6` | Carried Count | Stale outer counter | 3 | `[1, 2]` | `[1, 1]` |
| `e-loops-3` | Stuck on Ten | Infinite loop | 3 | `Infinite loop (n keeps growing)` | `1` |
| `f-loops-1` | Lopsided Pairs | zip() stops early | 3 | `2` | `0` |
| `f-loops-2` | Head Count | enumerate() starts at 0 | 3 | `['0. Asha', '1. Bo']` | `['1. Asha', '2. Bo']` |
| `f-loops-3` | Last Word | Loop variable after the loop | 6 | `'milk'` | `'coffee'` |
| `f-loops-4` | Rocket Science | Countdown direction | 3 | `[]` | `[3, 2, 1]` |
| `f-loops-5` | Compound It | Same base every time | 4 | `110.0` | `133.1` |
| `f-loops-6` | Double Booking | Inner loop repeats pairs | 4 | `16` | `6` |
| `f-loops-7` | Skipping Stairs | Counter changed twice | 7 | `[1, 3]` | `[1, 2, 3, 4]` |
| `f-loops-8` | Savings Goal | Checked too late | 4 | `5` | `4` |
| `f-loops-9` | Odd Jobs | continue skips the update | 8 | `1` | `4` |
| `ok-loops-6` | Early Bird | None, bluff: else on a for loop | Ship it | `-1` | `-1` |
| `ok-loops-7` | Halving Time | None, bluff: Loop with no counter | Ship it | `4` | `4` |
| `ok-loops-8` | Reverse Gear | None, bluff: Deleting while looping | Ship it | `[3]` | `[3]` |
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
| `b-str-2` | Shouted Match | Case sensitivity | 2 | `False` | `True` |
| `b-str-5` | Ghost Replace | String immutability | 2 | `'lab notes'` | `'lab-notes'` |
| `b-str-6` | Lost Duplicates | Unique set vs list | 2 | `2` | `3` |
| `c-str-2` | Strict Extension | Case sensitivity | 4 | `False` | `True` |
| `c-str-4` | String Theory | join separator | 2 | `'hellolab'` | `'hello lab'` |
| `c-str-5` | Unchanged Upper | String immutability | 2 | `'gwist'` | `'GWIST'` |
| `c-str-6` | Piggy Bank | Dict iteration | 3 | `3` | `30` |
| `d-str-1` | Every Other Missed | Slice step | 3 | `'abcdef'` | `'ace'` |
| `d-str-2` | Capitalized Check | Case sensitivity | 5 | `False` | `True` |
| `d-str-5` | Untrimmed Email | String immutability | 2 | `'  A@B.EDU  '` | `'a@b.edu'` |
| `d-str-6` | Column Trouble | Wrong delimiter | 3 | `['a,b,c']` | `['a', 'b', 'c']` |
| `e-str-2` | Letter Radar | Case sensitivity | 2 | `False` | `True` |
| `e-str-5` | Sticky Hashtag | String immutability | 2 | `'#stem'` | `'stem'` |
| `e-str-6` | Paper Chain | join separator | 2 | `'lab-set-e'` | `'lab/set-e'` |
| `f-str-2` | Trim Trouble | strip() takes letters, not words | 2 | `'e'` | `'text'` |
| `f-str-3` | Shared Shelf | Copies of one list | 3 | `[[1, 0], [1, 0]]` | `[[1, 0], [0, 0]]` |
| `f-str-4` | Number Order | Sorting numbers as text | 2 | `['10', '2', '9']` | `['2', '9', '10']` |
| `f-str-5` | Palindrome Party | Spaces and capitals left in | 2 | `False` | `True` |
| `f-str-7` | Initial Reaction | Wrong slice | 4 | `'AdLovelac'` | `'AL'` |
| `f-str-8` | Phone Book | Keys and values mixed up | 4 | `'12'` | `'Mia'` |
| `f-str-9` | Censor Bar | Only the last change kept | 4 | `'tea and *'` | `'* and *'` |
| `f-str-10` | Missing Middle | Key error hidden by a default | 2 | `1` | `0` |
| `ok-strings-6` | Mirror Mirror | None, bluff: Slice with a step of -1 | Ship it | `'now it ship'` | `'now it ship'` |
| `ok-strings-7` | Set Dressing | None, bluff: set() loses the order | Ship it | `2` | `2` |
| `ok-strings-8` | Safe Copy | None, bluff: Changes a list argument? | Ship it | `['pen', 'ink']` | `['pen', 'ink']` |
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
| `b-algo-4` | Shared Counter | Copy vs reference | 2 | `(85, 85)` | `(80, 85)` |
| `b-algo-5` | One Step Short | Two-pointer bound | 7 | `IndexError (r moves right past end)` | `True` |
| `b-algo-6` | Halfway Swap | Swap clobber | 4 | `(8, 8)` | `(8, 3)` |
| `c-algo-1` | Short Midpoint | Binary search midpoint | 4 | `Infinite loop (mid stays at 0)` | `3` |
| `c-algo-2` | Top Score Last | Sort direction | 2 | `55` | `92` |
| `c-algo-4` | Aliased Matrix | Copy vs reference | 2 | `[[0, 1], [0, 1]]` | `[[0, 1], [0, 0]]` |
| `c-algo-5` | Missed Duplicate | Linear scan condition | 3 | `True` | `False` |
| `c-algo-6` | Where's the Winner | Value vs index | 5 | `IndexError (best_i became 9)` | `1` |
| `d-algo-1` | Front Door | Binary search bound | 2 | `-1` | `0` |
| `d-algo-2` | Reversed Median | Sorting missing | 3 | `1` | `5` |
| `d-algo-3` | Bad List Sum Base | Recursion base case | 3 | `3` | `2` |
| `d-algo-4` | Leaked Backup | Copy vs reference | 2 | `([1, 2], [1, 2])` | `([1, 2, 3], [1, 2])` |
| `d-algo-5` | Headcount | Scan range | 3 | `1` | `2` |
| `d-algo-6` | Lost Max Key | Comparison direction | 4 | `'ai'` | `'robotics'` |
| `e-algo-5` | Odd Couple | Two-pointer check | 3 | `True` | `False` |
| `f-algo-1` | Common Ground | Wrong pair in gcd | 3 | `8` | `4` |
| `f-algo-2` | Sliding Scale | Window never slides | 5 | `12` | `7` |
| `f-algo-3` | Merge Conflict | Leftovers dropped | 8 | `[1, 2, 4]` | `[1, 2, 4, 9]` |
| `f-algo-4` | Bubble Trouble | One pass only | 3 | `[2, 1, 3]` | `[1, 2, 3]` |
| `f-algo-5` | Two Sum | Uses the same item twice | 3 | `True` | `False` |
| `f-algo-6` | Stack Overflow | Closing bracket not matched | 7 | `True` | `False` |
| `f-algo-7` | Prefix Panic | Prefix sum off by one | 5 | `2` | `5` |
| `f-algo-8` | Staircase | Wrong recurrence | 4 | `4` | `5` |
| `f-algo-9` | Quick Sorted | Equal items lost | 6 | `[1, 2]` | `[1, 2, 2]` |
| `ok-algorithms-6` | Half Price Search | None, bluff: left < right | Ship it | `2` | `2` |
| `ok-algorithms-7` | Euclid's Trick | None, bluff: Swapped arguments | Ship it | `4` | `4` |
| `ok-algorithms-8` | Majority Report | None, bluff: Only one candidate kept | Ship it | `'a'` | `'a'` |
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
| `b-ml-3` | Giant Leap | Missing learning rate | 2 | `-4.0` | `0.5` |
| `b-ml-4` | Familiar Faces | Data leakage | 3 | `([1, 2], [2, 3, 4])` | `([1, 2], [3, 4])` |
| `c-ml-1` | Biased Variance | Wrong denominator | 4 | `2.67` | `4.0` |
| `c-ml-2` | Truncated Ratio | Integer division | 3 | `0` | `1.5` |
| `c-ml-3` | Uphill Battle | Gradient descent sign | 3 | `6.0` | `4.0` |
| `c-ml-4` | Answer Sheet | Data leakage | 3 | `35.33` | `3.0` |
| `c-ml-5` | Min-Max Range | Normalization formula | 3 | `0.25` | `0.5` |
| `c-ml-6` | Half-Normalized Softmax | Wrong denominator | 2 | `[0.33, 1.0]` | `[0.25, 0.75]` |
| `d-ml-1` | Wrong Class Mean | Wrong denominator | 3 | `2.5` | `5.0` |
| `d-ml-2` | Flatlined | Integer division | 3 | `0.0` | `0.25` |
| `d-ml-4` | Test Outlier Leak | Data leakage | 2 | `[-98, -96]` | `[-2, 0]` |
| `d-ml-5` | Error Pile-up | Missing divisor | 3 | `6` | `3.0` |
| `d-ml-6` | Flipped F1 Weight | Formula factor | 4 | `0.4` | `0.8` |
| `e-ml-2` | Rounded Loss Weight | Integer division | 3 | `1` | `1.25` |
| `e-ml-4` | Full-Dataset Mean | Data leakage | 3 | `48.0` | `3.0` |
| `e-ml-5` | Zero Loss Club | SSE missing square | 3 | `0` | `8` |
| `e-ml-6` | Long Odds | Wrong denominator | 3 | `0.25` | `0.2` |
| `f-ml-1` | Soft Max | Not normalised | 4 | `[1.0, 1.0]` | `[0.5, 0.5]` |
| `f-ml-2` | Best Guess | max() instead of its position | 3 | `1` | `2` |
| `f-ml-3` | Harmonic Mix-up | Average instead of F1 | 5 | `0.6` | `0.33` |
| `f-ml-4` | Sigmoid Slip | Sign in the exponent | 3 | `0.12` | `0.88` |
| `f-ml-5` | One Hot Mess | Wrong position | 3 | `[0, 0, 1]` | `[1, 0, 0]` |
| `f-ml-6` | Cosine Crime | Missing square root | 4 | `0.2` | `1.0` |
| `f-ml-8` | Heavy Weights | Penalty has the wrong sign | 4 | `0.0` | `2.0` |
| `f-ml-9` | Outlier Alert | Median of unsorted data | 2 | `1` | `5` |
| `f-ml-10` | Percent Sign | Error divided by the guess | 3 | `50.0` | `100.0` |
| `ok-ml-6` | Split Decision | None, bluff: Test set comes last | Ship it | `([1, 2, 3], [4])` | `([1, 2, 3], [4])` |
| `ok-ml-7` | Clip Art | None, bluff: min() inside max() | Ship it | `10` | `10` |
| `ok-ml-8` | Zero Division | None, bluff: Early return of 0.0 | Ship it | `0.0` | `0.0` |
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
| `d-boss-2` | Broken Reverse Slice | 2 bugs: step + bound | 2, 3 | `'l'` | `'al'` |
| `d-boss-3` | Reversed Discount | 2 bugs: op + boundary | 2, 3 | `50` | `45.0` |
| `d-boss-5` | Corrupt Word Tally | 2 bugs: immutability + overwrite | 4, 5 | `{'Py': 1, 'py': 1}` | `{'py': 2}` |
| `d-boss-6` | Runaway Step | 2 bugs: int div + sign | 2, 3 | `2.0` | `1.5` |
| `e-boss-1` | Twisted Top Score | 2 bugs: sort + slice | 2, 3 | `[10]` | `[40, 30]` |
| `e-boss-2` | Stuck Min-Max | 2 bugs: int div + formula | 3, 4 | `0` | `0.5` |
| `e-boss-5` | Inflated Weight | 2 bugs: sign + unscaled grad | 2, 3 | `2.8` | `1.6` |
| `e-boss-6` | Bad Power Loop | 2 bugs: init + op | 2, 4 | `6` | `8` |
| `f-boss-1` | Leaky Bucket | 2 bugs: sign + reset | 6, 7 | `(3, -3)` | `(10, 6)` |
| `f-boss-2` | Night Bus | 2 bugs: wrap + count | 3, 5 | `0` | `3` |
| `f-boss-3` | Podium Finish | 2 bugs: direction + slice | 2, 4 | `['A', 'C']` | `['B', 'C', 'A']` |
| `f-boss-4` | Vote Count | 2 bugs: spaces + default | 4, 5 | `{'mia': 2, 'mia ': 2}` | `{'mia': 2}` |
| `f-boss-5` | Learning Curve | 2 bugs: sign + stale weight | 4, 5 | `-8.0` | `6.0` |
| `f-boss-6` | Spiral Stairs | 2 bugs: base case + step | 3, 5 | `5` | `12` |
| `f-boss-7` | Library Fines | 2 bugs: grace + cap | 4, 6 | `50` | `10` |
| `f-boss-8` | Echo Server | 2 bugs: slice + separator | 3, 4 | `'shipit'` | `'on friday'` |
| `ok-boss-6` | Change Machine | None, bluff: Greedy with a while inside a for | Ship it | `[10, 5, 2, 1]` | `[10, 5, 2, 1]` |
| `ok-boss-7` | Run Length | None, bluff: Flush after the loop | Ship it | `'a2b1'` | `'a2b1'` |
| `ok-boss-8` | Moving Average | None, bluff: Slice past the start? | Ship it | `[2.0, 3.0, 5.0]` | `[2.0, 3.0, 5.0]` |
| `ok-boss-1` | Clean Sweep | None, bluff: Two filters in a row | Ship it | `60.0` | `60.0` |
| `ok-boss-2` | Diagonal Alley | None, bluff: Grid built with a loop | Ship it | `[[1, 0], [0, 1]]` | `[[1, 0], [0, 1]]` |
| `ok-boss-3` | Golden Spiral | None, bluff: Two base cases | Ship it | `8` | `8` |
| `ok-boss-4` | Coupon Season | None, bluff: >= with a discount | Ship it | `80.0` | `80.0` |
| `ok-boss-5` | Case Closed | None, bluff: lower() and get() | Ship it | `{'a': 2, 'b': 1}` | `{'a': 2, 'b': 1}` |

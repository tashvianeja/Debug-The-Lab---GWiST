# Verify all 42 Debug the Lab puzzles by executing buggy & fixed Python snippets.
# Saves verified JSON to scripts/verified_puzzles.json so we can embed it cleanly in index.html.
import json, math, os, copy

# Each puzzle entry has:
#   level, id, title, concept, lines, bugLines (1-based), fixedLines (dict line_no -> new text),
#   call (Python expr to evaluate), input, expected, actual, hint, explanation, fix
#   optional: infiniteGuard (bool) for infinite loop puzzle

PUZZLES = [
    # ================= LEVEL 1: BASICS =================
    {
        "level": 0, "id": "basics-1",
        "title": "The Short Sum", "concept": "Off-by-one",
        "lines": [
            "def sum_to_n(n):",
            "    total = 0",
            "    for i in range(1, n):",
            "        total += i",
            "    return total",
        ],
        "bugLines": [3],
        "fixed": {3: "    for i in range(1, n + 1):"},
        "call": "sum_to_n(5)",
        "input": "sum_to_n(5)",
        "expected": "15", "actual": "10",
        "hint": "Check which number the loop stops right before.",
        "explanation": "In Python, range(1, n) stops at n - 1, so 5 was never added. Use range(1, n + 1) to include n.",
        "fix": "for i in range(1, n + 1):",
    },
    {
        "level": 0, "id": "basics-2",
        "title": "Zeroed Out", "concept": "Wrong initialisation",
        "lines": [
            "def product(nums):",
            "    result = 0",
            "    for x in nums:",
            "        result *= x",
            "    return result",
        ],
        "bugLines": [2],
        "fixed": {2: "    result = 1"},
        "call": "product([2, 3, 4])",
        "input": "product([2, 3, 4])",
        "expected": "24", "actual": "0",
        "hint": "Think about the starting value when you multiply repeatedly.",
        "explanation": "Anything multiplied by 0 stays 0 forever. Initialize result to 1 (the multiplicative identity) before multiplying.",
        "fix": "result = 1",
    },
    {
        "level": 0, "id": "basics-3",
        "title": "Even Check", "concept": "Wrong operator",
        "lines": [
            "def is_even(n):",
            "    remainder = n / 2",
            "    if remainder == 0:",
            "        return True",
            "    return False",
        ],
        "bugLines": [2],
        "fixed": {2: "    remainder = n % 2"},
        "call": "is_even(8)",
        "input": "is_even(8)",
        "expected": "True", "actual": "False",
        "hint": "Which operator gives the remainder instead of the quotient?",
        "explanation": "Using / divides 8 by 2 to get 4.0, not the remainder. Use the modulo operator % to check n % 2 == 0.",
        "fix": "remainder = n % 2",
    },
    {
        "level": 0, "id": "basics-4",
        "title": "Flipped Score", "concept": "Swapped variables",
        "lines": [
            "def percent(scored, total):",
            "    ratio = total / scored",
            "    pct = ratio * 100",
            "    return round(pct)",
        ],
        "bugLines": [2],
        "fixed": {2: "    ratio = scored / total"},
        "call": "percent(40, 50)",
        "input": "percent(40, 50)",
        "expected": "80", "actual": "125",
        "hint": "A percentage shouldn't exceed 100% when you scored 40 out of 50.",
        "explanation": "The numerator and denominator are swapped — total / scored gives 1.25 instead of 0.8. Divide scored by total.",
        "fix": "ratio = scored / total",
    },
    {
        "level": 0, "id": "basics-5",
        "title": "Half-Baked Average", "concept": "Operator precedence",
        "lines": [
            "def avg_two(a, b):",
            "    mid = a + b / 2",
            "    return mid",
        ],
        "bugLines": [2],
        "fixed": {2: "    mid = (a + b) / 2"},
        "call": "avg_two(10, 20)",
        "input": "avg_two(10, 20)",
        "expected": "15.0", "actual": "20.0",
        "hint": "Remember which math operation Python runs first.",
        "explanation": "Division happens before addition, so Python computed 10 + (20 / 2) = 20.0. Wrap (a + b) in parentheses first.",
        "fix": "mid = (a + b) / 2",
    },
    {
        "level": 0, "id": "basics-6",
        "title": "Shy Champion", "concept": "Wrong comparison",
        "lines": [
            "def find_max(nums):",
            "    best = nums[0]",
            "    for x in nums[1:]:",
            "        if x < best:",
            "            best = x",
            "    return best",
        ],
        "bugLines": [4],
        "fixed": {4: "        if x > best:"},
        "call": "find_max([3, 9, 2, 7])",
        "input": "find_max([3, 9, 2, 7])",
        "expected": "9", "actual": "2",
        "hint": "Is the comparison updating best when it finds a larger value?",
        "explanation": "The < sign keeps the smallest number instead of the largest. Flip it to x > best so bigger values win.",
        "fix": "if x > best:",
    },

    # ================= LEVEL 2: CONDITIONS =================
    {
        "level": 1, "id": "cond-1",
        "title": "Too Welcoming Gate", "concept": "and / or mix-up",
        "lines": [
            "def in_range(x):",
            "    low, high = 1, 10",
            "    if x >= low or x <= high:",
            "        return True",
            "    return False",
        ],
        "bugLines": [3],
        "fixed": {3: "    if x >= low and x <= high:"},
        "call": "in_range(25)",
        "input": "in_range(25)",
        "expected": "False", "actual": "True",
        "hint": "Can a single number fail both halves of that condition?",
        "explanation": "25 >= 1 is True, so with 'or' the whole condition passes even though 25 > 10. Both bounds must hold, so use 'and'.",
        "fix": "if x >= low and x <= high:",
    },
    {
        "level": 1, "id": "cond-2",
        "title": "Backwards Library", "concept": "Inverted condition",
        "lines": [
            "def can_borrow(overdue, count):",
            "    if not overdue:",
            "        return False",
            "    if count >= 5:",
            "        return False",
            "    return True",
        ],
        "bugLines": [2],
        "fixed": {2: "    if overdue:"},
        "call": "can_borrow(False, 2)",
        "input": "can_borrow(overdue=False, count=2)",
        "expected": "True", "actual": "False",
        "hint": "Read line 2 out loud as an English sentence.",
        "explanation": "With 'not overdue', clean accounts (overdue=False) get blocked right away. Remove 'not' so only overdue accounts return False.",
        "fix": "if overdue:",
    },
    {
        "level": 1, "id": "cond-3",
        "title": "Unreachable A", "concept": "Branch ordering",
        "lines": [
            "def letter_grade(score):",
            "    if score >= 70:",
            "        return 'C'",
            "    elif score >= 90:",
            "        return 'A'",
            "    return 'B'",
        ],
        "bugLines": [2],
        "fixed": {2: "    if score >= 90:", 4: "    elif score >= 70:", 3: "        return 'A'", 5: "        return 'C'"},
        "call": "letter_grade(95)",
        "input": "letter_grade(95)",
        "expected": "'A'", "actual": "'C'",
        "hint": "Which branch catches a score of 95 before the others even run?",
        "explanation": "Because 95 >= 70 is checked first, Python returns 'C' immediately and never reaches the >= 90 check. Put the strictest threshold first.",
        "fix": "if score >= 90: return 'A'  # check before >= 70",
        "nearMiss": {"4": "Great instinct — line 4 is never reached because an earlier line already grabbed 95!"},
    },
    {
        "level": 1, "id": "cond-4",
        "title": "Twelfth Birthday", "concept": "Missing edge case",
        "lines": [
            "def ticket_price(age):",
            "    if age < 12:",
            "        return 100",
            "    elif age >= 60:",
            "        return 120",
            "    return 200",
        ],
        "bugLines": [2],
        "fixed": {2: "    if age <= 12:"},
        "call": "ticket_price(12)",
        "input": "ticket_price(12)  # kids 12 & under pay 100",
        "expected": "100", "actual": "200",
        "hint": "Look closely at the boundary when age is exactly 12.",
        "explanation": "age < 12 excludes 12-year-olds, sending them to the adult price of 200. Use age <= 12 to include the boundary.",
        "fix": "if age <= 12:",
    },
    {
        "level": 1, "id": "cond-5",
        "title": "Every Day Is a Weekday", "concept": "De Morgan's trap",
        "lines": [
            "def is_weekday(day):",
            "    if day != 'Sat' or day != 'Sun':",
            "        return True",
            "    return False",
        ],
        "bugLines": [2],
        "fixed": {2: "    if day != 'Sat' and day != 'Sun':"},
        "call": "is_weekday('Sat')",
        "input": "is_weekday('Sat')",
        "expected": "False", "actual": "True",
        "hint": "If day is 'Sat', is it still not equal to 'Sun'?",
        "explanation": "A day can't be both 'Sat' and 'Sun' at once, so '!= Sat or != Sun' is always True. Change 'or' to 'and'.",
        "fix": "if day != 'Sat' and day != 'Sun':",
    },
    {
        "level": 1, "id": "cond-6",
        "title": "Stolen Medal", "concept": "if vs elif",
        "lines": [
            "def badge(points):",
            "    tier = 'Bronze'",
            "    if points >= 90:",
            "        tier = 'Gold'",
            "    if points >= 60:",
            "        tier = 'Silver'",
            "    return tier",
        ],
        "bugLines": [5],
        "fixed": {5: "    elif points >= 60:"},
        "call": "badge(95)",
        "input": "badge(95)",
        "expected": "'Gold'", "actual": "'Silver'",
        "hint": "What happens to tier after line 4 runs?",
        "explanation": "Because line 5 is a separate 'if' instead of 'elif', 95 >= 60 also runs and overwrites 'Gold' with 'Silver'.",
        "fix": "elif points >= 60:",
    },

    # ================= LEVEL 3: LOOPS =================
    {
        "level": 2, "id": "loops-1",
        "title": "Short-Term Memory", "concept": "Accumulator reset",
        "lines": [
            "def count_vowels(word):",
            "    for ch in word:",
            "        count = 0",
            "        if ch in 'aeiou':",
            "            count += 1",
            "    return count",
        ],
        "bugLines": [3],
        "fixed": {2: "    count = 0\n    for ch in word:", 3: ""},
        "call": "count_vowels('plaksha')",
        "input": "count_vowels('plaksha')",
        "expected": "2", "actual": "1",
        "hint": "Does the counter remember what it saw on earlier letters?",
        "explanation": "count = 0 sits inside the loop, so it wipes the tally on every letter and only reflects the last one ('a'). Move it above the loop.",
        "fix": "count = 0  # placed BEFORE the for loop",
    },
    {
        "level": 2, "id": "loops-2",
        "title": "Hasty Verdict", "concept": "Early return",
        "lines": [
            "def all_positive(nums):",
            "    for x in nums:",
            "        if x <= 0:",
            "            return False",
            "        return True",
    ],
        "bugLines": [5],
        "fixed": {5: "    return True"},
        "call": "all_positive([4, -1, 7])",
        "input": "all_positive([4, -1, 7])",
        "expected": "False", "actual": "True",
        "hint": "Watch the indentation of that final return statement.",
        "explanation": "return True is indented inside the loop, so it celebrates after checking just 4 and never inspects -1. Unindent it so it runs after the loop ends.",
        "fix": "    return True  # aligned with 'for'",
    },
    {
        "level": 2, "id": "loops-3",
        "title": "Runaway Rocket", "concept": "Infinite loop",
        "lines": [
            "def countdown(n):",
            "    steps = []",
            "    while n > 0:",
            "        steps.append(n)",
            "        n = n + 1",
            "    return steps",
        ],
        "bugLines": [5],
        "fixed": {5: "        n = n - 1"},
        "call": "countdown(3)",
        "input": "countdown(3)",
        "expected": "[3, 2, 1]", "actual": "Infinite loop (3, 4, 5, ...)",
        "hint": "Is n moving closer to stopping the while loop or further away?",
        "explanation": "Adding 1 makes n grow forever, so while n > 0 never becomes False. Subtract 1 (n = n - 1) to count down to 0.",
        "fix": "n = n - 1",
        "infiniteGuard": True,
    },
    {
        "level": 2, "id": "loops-4",
        "title": "Shifting Seats", "concept": "Mutating while looping",
        "lines": [
            "def remove_evens(nums):",
            "    for x in nums:",
            "        if x % 2 == 0:",
            "            nums.remove(x)",
            "    return nums",
        ],
        "bugLines": [4],
        "fixed": {1: "def remove_evens(nums):", 2: "    return [x for x in nums if x % 2 != 0]", 3: "", 4: "", 5: ""},
        "call": "remove_evens([2, 4, 6])",
        "input": "remove_evens([2, 4, 6])",
        "expected": "[]", "actual": "[4]",
        "hint": "What happens to the next item's index right after you delete one?",
        "explanation": "Calling nums.remove(x) while iterating shifts 4 into index 0, so Python jumps straight over it to 6! Build a new filtered list instead.",
        "fix": "return [x for x in nums if x % 2 != 0]",
        "nearMiss": {"2": "Super close! Looping over nums is fine — tap the line that mutates nums mid-loop."},
    },
    {
        "level": 2, "id": "loops-5",
        "title": "First Not Last", "concept": "Premature break",
        "lines": [
            "def last_index(items, target):",
            "    found = -1",
            "    for i, val in enumerate(items):",
            "        if val == target:",
            "            found = i",
            "            break",
            "    return found",
        ],
        "bugLines": [6],
        "fixed": {6: ""},
        "call": "last_index(['a', 'b', 'a', 'c'], 'a')",
        "input": "last_index(['a', 'b', 'a', 'c'], 'a')",
        "expected": "2", "actual": "0",
        "hint": "Should the search stop the instant it finds a match?",
        "explanation": "break exits the loop after the very first 'a' at index 0. Removing break lets found keep updating until the last match at index 2.",
        "fix": "# remove the break line",
    },
    {
        "level": 2, "id": "loops-6",
        "title": "Snowballing Rows", "concept": "Stale outer accumulator",
        "lines": [
            "def row_sums(grid):",
            "    out = []",
            "    total = 0",
            "    for row in grid:",
            "        for x in row:",
            "            total += x",
            "        out.append(total)",
            "    return out",
        ],
        "bugLines": [3],
        "fixed": {3: "", 4: "    for row in grid:\n        total = 0"},
        "call": "row_sums([[1, 2], [3, 4]])",
        "input": "row_sums([[1, 2], [3, 4]])",
        "expected": "[3, 7]", "actual": "[3, 10]",
        "hint": "Should total carry over from row 1 into row 2?",
        "explanation": "total = 0 is outside the outer loop, so row 2 starts at 3 instead of 0. Reset total = 0 inside 'for row in grid:'.",
        "fix": "for row in grid:\n    total = 0",
    },

    # ================= LEVEL 4: STRINGS & DATA STRUCTURES =================
    {
        "level": 3, "id": "str-1",
        "title": "Clipped Prefix", "concept": "Slice end bound",
        "lines": [
            "def first_three(word):",
            "    chunk = word[0:2]",
            "    return chunk",
        ],
        "bugLines": [2],
        "fixed": {2: "    chunk = word[0:3]"},
        "call": "first_three('Plaksha')",
        "input": "first_three('Plaksha')",
        "expected": "'Pla'", "actual": "'Pl'",
        "hint": "Count how many characters a slice [start:stop] actually takes.",
        "explanation": "In Python slicing, the stop index is exclusive, so word[0:2] only grabs indices 0 and 1. Use word[0:3] (or word[:3]).",
        "fix": "chunk = word[0:3]",
    },
    {
        "level": 3, "id": "str-2",
        "title": "Quiet Capitals", "concept": "Case sensitivity",
        "lines": [
            "def count_a(text):",
            "    total = 0",
            "    for ch in text:",
            "        if ch == 'a':",
            "            total += 1",
            "    return total",
        ],
        "bugLines": [4],
        "fixed": {4: "        if ch.lower() == 'a':"},
        "call": "count_a('Ananya')",
        "input": "count_a('Ananya')  # case-insensitive",
        "expected": "3", "actual": "2",
        "hint": "Check whether uppercase 'A' is treated the same as lowercase 'a'.",
        "explanation": "'A' == 'a' is False in Python, so the leading 'A' in 'Ananya' was missed. Compare ch.lower() == 'a'.",
        "fix": "if ch.lower() == 'a':",
    },
    {
        "level": 3, "id": "str-3",
        "title": "Stuck Tally", "concept": "Dict overwrite",
        "lines": [
            "def char_freq(s):",
            "    counts = {}",
            "    for ch in s:",
            "        counts[ch] = 1",
            "    return counts",
        ],
        "bugLines": [4],
        "fixed": {4: "        counts[ch] = counts.get(ch, 0) + 1"},
        "call": "char_freq('aab')",
        "input": "char_freq('aab')",
        "expected": "{'a': 2, 'b': 1}", "actual": "{'a': 1, 'b': 1}",
        "hint": "Look at what happens the second time 'a' shows up.",
        "explanation": "Assigning counts[ch] = 1 resets the count every time a letter repeats. Increment it using counts.get(ch, 0) + 1.",
        "fix": "counts[ch] = counts.get(ch, 0) + 1",
    },
    {
        "level": 3, "id": "str-4",
        "title": "Box Inside a Box", "concept": "append vs extend",
        "lines": [
            "def combine(a, b):",
            "    out = list(a)",
            "    out.append(b)",
            "    return out",
        ],
        "bugLines": [3],
        "fixed": {3: "    out.extend(b)"},
        "call": "combine([1, 2], [3, 4])",
        "input": "combine([1, 2], [3, 4])",
        "expected": "[1, 2, 3, 4]", "actual": "[1, 2, [3, 4]]",
        "hint": "Compare adding one item versus unpacking all items from b.",
        "explanation": "append() drops the entire list b inside out as a single nested element. Use extend() to add each item individually.",
        "fix": "out.extend(b)",
    },
    {
        "level": 3, "id": "str-5",
        "title": "Stubborn Spaces", "concept": "String immutability",
        "lines": [
            "def clean_name(raw):",
            "    raw.strip()",
            "    return raw.title()",
        ],
        "bugLines": [2],
        "fixed": {2: "    raw = raw.strip()"},
        "call": "clean_name('  gwist  ')",
        "input": "clean_name('  gwist  ')",
        "expected": "'Gwist'", "actual": "'  Gwist  '",
        "hint": "Strings in Python can never be changed in place.",
        "explanation": "raw.strip() returns a brand-new trimmed string, which was immediately thrown away. Save it back with raw = raw.strip().",
        "fix": "raw = raw.strip()",
    },
    {
        "level": 3, "id": "str-6",
        "title": "Lone Survivor", "concept": "Group overwrite",
        "lines": [
            "def group_by_len(words):",
            "    groups = {}",
            "    for w in words:",
            "        size = len(w)",
            "        groups[size] = [w]",
            "    return groups",
        ],
        "bugLines": [5],
        "fixed": {5: "        groups.setdefault(size, []).append(w)"},
        "call": "group_by_len(['hi', 'ai', 'lab'])",
        "input": "group_by_len(['hi', 'ai', 'lab'])",
        "expected": "{2: ['hi', 'ai'], 3: ['lab']}", "actual": "{2: ['ai'], 3: ['lab']}",
        "hint": "Where did 'hi' go when 'ai' had the same length?",
        "explanation": "groups[size] = [w] replaces the entire list whenever a new word shares a length. Use setdefault(size, []).append(w) to keep all words.",
        "fix": "groups.setdefault(size, []).append(w)",
    },

    # ================= LEVEL 5: ALGORITHMS =================
    {
        "level": 4, "id": "algo-1",
        "title": "Missed the Last Door", "concept": "Binary search bounds",
        "lines": [
            "def bsearch(nums, target):",
            "    lo, hi = 0, len(nums) - 1",
            "    while lo < hi:",
            "        mid = (lo + hi) // 2",
            "        if nums[mid] == target:",
            "            return mid",
            "        elif nums[mid] < target:",
            "            lo = mid + 1",
            "        else:",
            "            hi = mid - 1",
            "    return -1",
        ],
        "bugLines": [3],
        "fixed": {3: "    while lo <= hi:"},
        "call": "bsearch([2, 4, 6, 8], 8)",
        "input": "bsearch([2, 4, 6, 8], 8)",
        "expected": "3", "actual": "-1",
        "hint": "What happens when lo and hi meet at the target index?",
        "explanation": "When lo == hi == 3, the loop stops before checking nums[3] = 8. Use while lo <= hi to inspect the final remaining element.",
        "fix": "while lo <= hi:",
    },
    {
        "level": 4, "id": "algo-2",
        "title": "Upside-Down Pass", "concept": "Sorting comparator",
        "lines": [
            "def bubble_pass(nums):",
            "    arr = list(nums)",
            "    for i in range(len(arr) - 1):",
            "        if arr[i] < arr[i + 1]:",
            "            arr[i], arr[i + 1] = arr[i + 1], arr[i]",
            "    return arr",
        ],
        "bugLines": [4],
        "fixed": {4: "        if arr[i] > arr[i + 1]:"},
        "call": "bubble_pass([5, 1, 4])",
        "input": "bubble_pass([5, 1, 4])  # ascending order",
        "expected": "[1, 4, 5]", "actual": "[5, 4, 1]",
        "hint": "Which neighbor should bubble toward the right for ascending order?",
        "explanation": "Swapping when arr[i] < arr[i + 1] pushes smaller values right, sorting descending. Flip the sign to arr[i] > arr[i + 1].",
        "fix": "if arr[i] > arr[i + 1]:",
    },
    {
        "level": 4, "id": "algo-3",
        "title": "Collapsing Tower", "concept": "Recursion base case",
        "lines": [
            "def factorial(n):",
            "    if n <= 1:",
            "        return 0",
            "    return n * factorial(n - 1)",
        ],
        "bugLines": [3],
        "fixed": {3: "        return 1"},
        "call": "factorial(4)",
        "input": "factorial(4)",
        "expected": "24", "actual": "0",
        "hint": "Every recursive call multiplies by whatever the base case hands back.",
        "explanation": "Returning 0 at the bottom multiplies the entire chain by 0! Both 0! and 1! equal 1, so the base case must return 1.",
        "fix": "return 1",
    },
    {
        "level": 4, "id": "algo-4",
        "title": "Twin Shadows", "concept": "Copy vs reference",
        "lines": [
            "def add_tag(items, tag):",
            "    tagged = items",
            "    tagged.append(tag)",
            "    return items, tagged",
        ],
        "bugLines": [2],
        "fixed": {2: "    tagged = items.copy()"},
        "call": "add_tag(['a', 'b'], 'new')",
        "input": "add_tag(['a', 'b'], 'new')",
        "expected": "(['a', 'b'], ['a', 'b', 'new'])", "actual": "(['a', 'b', 'new'], ['a', 'b', 'new'])",
        "hint": "Does assigning a list variable create a second independent list?",
        "explanation": "tagged = items creates an alias to the exact same list in memory, so appending mutates items too. Use items.copy() (or items[:]).",
        "fix": "tagged = items.copy()",
    },
    {
        "level": 4, "id": "algo-5",
        "title": "Left Behind", "concept": "Merge leftovers",
        "lines": [
            "def merge_sorted(a, b):",
            "    i = j = 0",
            "    out = []",
            "    while i < len(a) and j < len(b):",
            "        if a[i] <= b[j]:",
            "            out.append(a[i]); i += 1",
            "        else:",
            "            out.append(b[j]); j += 1",
            "    return out",
        ],
        "bugLines": [9],
        "fixed": {9: "    return out + a[i:] + b[j:]"},
        "call": "merge_sorted([1, 4], [2, 3, 5])",
        "input": "merge_sorted([1, 4], [2, 3, 5])",
        "expected": "[1, 2, 3, 4, 5]", "actual": "[1, 2, 3, 4]",
        "hint": "What happens to the remaining elements after one list runs out?",
        "explanation": "The while loop stops as soon as list a finishes, leaving 5 stranded in list b. Append any leftover slices: out + a[i:] + b[j:].",
        "fix": "return out + a[i:] + b[j:]",
    },
    {
        "level": 4, "id": "algo-6",
        "title": "Forgotten Runner-Up", "concept": "State update bug",
        "lines": [
            "def two_smallest(nums):",
            "    first = second = float('inf')",
            "    for x in nums:",
            "        if x < first:",
            "            second = x",
            "            first = x",
            "    return (first, second)",
        ],
        "bugLines": [5],
        "fixed": {5: "            second = first"},
        "call": "two_smallest([7, 3, 9])",
        "input": "two_smallest([7, 3, 9])",
        "expected": "(3, 7)", "actual": "(3, 3)",
        "hint": "When a new smallest arrives, what should happen to the old first place?",
        "explanation": "Line 5 sets second to the new value x instead of shifting the previous first into second. Write second = first to save the runner-up!",
        "fix": "second = first",
    },

    # ================= LEVEL 6: NUMBERS & ML =================
    {
        "level": 5, "id": "ml-1",
        "title": "Diluted Mean", "concept": "Wrong denominator",
        "lines": [
            "def mean_positive(nums):",
            "    pos = [x for x in nums if x > 0]",
            "    avg = sum(pos) / len(nums)",
            "    return round(avg, 2)",
        ],
        "bugLines": [3],
        "fixed": {3: "    avg = sum(pos) / len(pos)"},
        "call": "mean_positive([-5, 4, 6])",
        "input": "mean_positive([-5, 4, 6])",
        "expected": "5.0", "actual": "3.33",
        "hint": "Should the negative number count in the denominator?",
        "explanation": "It summed only the 2 positive numbers (10) but divided by all 3 items (len(nums)). Divide by len(pos) to get 5.0.",
        "fix": "avg = sum(pos) / len(pos)",
    },
    {
        "level": 5, "id": "ml-2",
        "title": "Flattened Feature", "concept": "Integer division",
        "lines": [
            "def scale_feature(val, max_val):",
            "    norm = val // max_val",
            "    return norm",
        ],
        "bugLines": [2],
        "fixed": {2: "    norm = val / max_val"},
        "call": "scale_feature(3, 4)",
        "input": "scale_feature(3, 4)",
        "expected": "0.75", "actual": "0",
        "hint": "Notice which division operator discards the decimal part.",
        "explanation": "Floor division // chops 0.75 straight down to 0, erasing the signal! Use true float division / instead.",
        "fix": "norm = val / max_val",
    },
    {
        "level": 5, "id": "ml-3",
        "title": "Climbing the Loss Hill", "concept": "Gradient descent sign",
        "lines": [
            "def gd_step(w, grad, lr):",
            "    step = lr * grad",
            "    w_new = w + step",
            "    return round(w_new, 2)",
        ],
        "bugLines": [3],
        "fixed": {3: "    w_new = w - step"},
        "call": "gd_step(2.0, 4.0, 0.1)",
        "input": "gd_step(w=2.0, grad=4.0, lr=0.1)",
        "expected": "1.6", "actual": "2.4",
        "hint": "Does gradient descent move WITH the slope or AGAINST it?",
        "explanation": "Adding lr * grad climbs uphill (gradient ascent) and increases loss! Subtract step: w_new = w - step.",
        "fix": "w_new = w - step",
    },
    {
        "level": 5, "id": "ml-4",
        "title": "Peeking at the Test Set", "concept": "Data leakage",
        "lines": [
            "def zscore_split(data, split):",
            "    mean = sum(data) / len(data)",
            "    train = [x - mean for x in data[:split]]",
            "    test = [x - mean for x in data[split:]]",
            "    return train, test",
        ],
        "bugLines": [2],
        "fixed": {2: "    mean = sum(data[:split]) / len(data[:split])"},
        "call": "zscore_split([2, 4, 100], 2)",
        "input": "zscore_split([2, 4, 100], split=2)",
        "expected": "([-1.0, 1.0], [97.0])", "actual": "([-33.33, -31.33], [64.67])",
        "hint": "Which subset should be allowed when computing the centering mean?",
        "explanation": "Computing mean over all data leaks the test outlier (100) into training! Fit statistics on data[:split] (train only).",
        "fix": "mean = sum(data[:split]) / len(data[:split])",
        "roundOutput": True,
    },
    {
        "level": 5, "id": "ml-5",
        "title": "Vanishing Errors", "concept": "MSE missing square",
        "lines": [
            "def mse(preds, actuals):",
            "    diffs = [p - y for p, y in zip(preds, actuals)]",
            "    return sum(diffs) / len(diffs)",
        ],
        "bugLines": [2],
        "fixed": {2: "    diffs = [(p - y) ** 2 for p, y in zip(preds, actuals)]"},
        "call": "mse([12, 8], [10, 10])",
        "input": "mse(preds=[12, 8], actuals=[10, 10])",
        "expected": "4.0", "actual": "0.0",
        "hint": "Why did an error of +2 and an error of -2 claim zero error?",
        "explanation": "Positive and negative errors cancel out unless you square them. Mean Squared Error needs (p - y) ** 2.",
        "fix": "diffs = [(p - y) ** 2 for p, y in zip(preds, actuals)]",
    },
    {
        "level": 5, "id": "ml-6",
        "title": "Precision or Recall?", "concept": "Metric denominator",
        "lines": [
            "def precision(tp, fp, fn):",
            "    denom = tp + fn",
            "    score = tp / denom",
            "    return round(score, 2)",
        ],
        "bugLines": [2],
        "fixed": {2: "    denom = tp + fp"},
        "call": "precision(6, 4, 2)",
        "input": "precision(tp=6, fp=4, fn=2)",
        "expected": "0.6", "actual": "0.75",
        "hint": "Precision asks: of everything we predicted positive, how many were right?",
        "explanation": "tp / (tp + fn) is actually Recall! Precision divides true positives by all positive predictions: tp + fp.",
        "fix": "denom = tp + fp",
    },

    # ================= LEVEL 7: BOSS (2 INTERACTING BUGS) =================
    {
        "level": 6, "id": "boss-1",
        "title": "Double-Trimmed Mean", "concept": "2 bugs: sort + denominator",
        "lines": [
            "def trimmed_mean(nums):",
            "    ordered = nums",
            "    inner = ordered[1:-1]",
            "    return round(sum(inner) / len(nums), 2)",
        ],
        "bugLines": [2, 4],
        "fixed": {2: "    ordered = sorted(nums)", 4: "    return round(sum(inner) / len(inner), 2)"},
        "call": "trimmed_mean([100, 10, 20, 1])",
        "input": "trimmed_mean([100, 10, 20, 1])",
        "expected": "15.0", "actual": "7.5",
        "hint": "Two issues team up: the extremes aren't at the ends, and the average divides by too many items.",
        "explanation": "Bug 1 (line 2): nums is never sorted, so [1:-1] trims 100 and 1 only by luck — wait: if unsorted like [10, 100, 1, 20] it trims 10 and 20! Wait let's use [10, 100, 1, 20] so line 2 actually changes the slice! Bug 2 (line 4): it divides by len(nums) (4) instead of len(inner) (2).",
        "fix": "ordered = sorted(nums)\nreturn round(sum(inner) / len(inner), 2)",
    },
    {
        "level": 6, "id": "boss-2",
        "title": "Sabotaged Leaderboard", "concept": "2 bugs: sort order + slice",
        "lines": [
            "def top_k(scores, k):",
            "    ranked = sorted(scores)",
            "    picked = ranked[:k - 1]",
            "    return picked",
        ],
        "bugLines": [2, 3],
        "fixed": {2: "    ranked = sorted(scores, reverse=True)", 3: "    picked = ranked[:k]"},
        "call": "top_k([40, 95, 72, 88], 2)",
        "input": "top_k([40, 95, 72, 88], k=2)",
        "expected": "[95, 88]", "actual": "[40]",
        "hint": "Check both the ranking direction and how many winners make the cut.",
        "explanation": "Bug 1 (line 2): sorted() defaults to ascending, putting the lowest score first instead of reverse=True. Bug 2 (line 3): [:k - 1] is off by one and drops a winner.",
        "fix": "ranked = sorted(scores, reverse=True)\npicked = ranked[:k]",
    },
    {
        "level": 6, "id": "boss-3",
        "title": "Runaway Trainer", "concept": "2 bugs: unscaled grad + sign",
        "lines": [
            "def train_step(w, xs, lr):",
            "    grad = sum(2 * w * x for x in xs)",
            "    w = w + lr * grad",
            "    return round(w, 2)",
        ],
        "bugLines": [2, 3],
        "fixed": {2: "    grad = sum(2 * w * x for x in xs) / len(xs)", 3: "    w = w - lr * grad"},
        "call": "train_step(2.0, [1, 3], 0.1)",
        "input": "train_step(w=2.0, xs=[1, 3], lr=0.1)",
        "expected": "1.2", "actual": "3.6",
        "hint": "One bug makes the gradient too big for the batch; the other walks the wrong way.",
        "explanation": "Bug 1 (line 2): grad sums across the batch without dividing by len(xs). Bug 2 (line 3): + lr * grad performs gradient ascent instead of descent (-).",
        "fix": "grad = sum(2 * w * x for x in xs) / len(xs)\nw = w - lr * grad",
    },
    {
        "level": 6, "id": "boss-4",
        "title": "Haunted Grid", "concept": "2 bugs: shared rows + bound",
        "lines": [
            "def identity_grid(n):",
            "    grid = [[0] * n] * n",
            "    for i in range(n - 1):",
            "        grid[i][i] = 1",
            "    return grid",
        ],
        "bugLines": [2, 3],
        "fixed": {2: "    grid = [[0] * n for _ in range(n)]", 3: "    for i in range(n):"},
        "call": "identity_grid(3)",
        "input": "identity_grid(3)",
        "expected": "[[1, 0, 0], [0, 1, 0], [0, 0, 1]]", "actual": "[[1, 1, 0], [1, 1, 0], [1, 1, 0]]",
        "hint": "Why did rows copy each other, AND why is the bottom-right corner still 0?",
        "explanation": "Bug 1 (line 2): [[0]*n]*n repeats references to ONE row, so editing one edits all three! Bug 2 (line 3): range(n - 1) stops short and misses index 2.",
        "fix": "grid = [[0] * n for _ in range(n)]\nfor i in range(n):",
    },
    {
        "level": 6, "id": "boss-5",
        "title": "Chaotic Checkout", "concept": "2 bugs: boundary + percent",
        "lines": [
            "def checkout(prices):",
            "    total = sum(prices)",
            "    if total > 100:",
            "        total = total * 0.2",
            "    return round(total, 2)",
        ],
        "bugLines": [3, 4],
        "fixed": {3: "    if total >= 100:", 4: "        total = total * 0.8"},
        "call": "checkout([60, 40])",
        "input": "checkout([60, 40])  # 20% off orders >= 100",
        "expected": "80.0", "actual": "100",
        "hint": "Test what happens at exactly 100, and what happens if the discount DOES trigger.",
        "explanation": "Bug 1 (line 3): total > 100 skips an exact order of 100 (should be >=). Bug 2 (line 4): multiplying by 0.2 charges only the discount amount instead of keeping 80% (0.8).",
        "fix": "if total >= 100:\n    total = total * 0.8",
    },
    {
        "level": 6, "id": "boss-6",
        "title": "Final Boss: Odd Fibonacci", "concept": "2 bugs: base case + step",
        "lines": [
            "def fib(n):",
            "    if n <= 0:",
            "        return 1",
            "    if n == 1:",
            "        return 1",
            "    return fib(n - 1) + fib(n - 3)",
        ],
        "bugLines": [3, 6],
        "fixed": {3: "        return 0", 6: "    return fib(n - 1) + fib(n - 2)"},
        "call": "fib(5)",
        "input": "fib(5)  # 0, 1, 1, 2, 3, 5",
        "expected": "5", "actual": "6",
        "hint": "Check what fib(0) returns and which two earlier terms get added.",
        "explanation": "Bug 1 (line 3): fib(0) should be 0, not 1. Bug 2 (line 6): Fibonacci adds the two previous terms (n - 1 and n - 2), not n - 3.",
        "fix": "return 0  # when n <= 0\nreturn fib(n - 1) + fib(n - 2)",
    },
]

# Fix boss-1 input so sorting genuinely changes the trimmed slice!
for p in PUZZLES:
    if p["id"] == "boss-1":
        p["call"] = "trimmed_mean([10, 100, 1, 20])"
        p["input"] = "trimmed_mean([10, 100, 1, 20])"
        p["expected"] = "15.0"
        p["actual"] = "25.25"
        p["explanation"] = "Bug 1 (line 2): nums is never sorted, so [1:-1] drops 10 and 20 while keeping the outliers 100 and 1! Bug 2 (line 4): it divides by len(nums) (4) instead of len(inner) (2)."

def run_snippet(lines, call_expr, round_output=False):
    src = "\n".join(lines)
    ns = {}
    exec(src, ns)
    val = eval(call_expr, ns)
    if round_output:
        val = (
            [round(x, 2) for x in val[0]],
            [round(x, 2) for x in val[1]],
        )
    return repr(val)

def apply_fixes(lines, fixed_dict):
    out = list(lines)
    for ln, text in sorted(fixed_dict.items()):
        out[ln - 1] = text
    return out

errors = []
for p in PUZZLES:
    # Verify basic schema
    assert 1 <= len(p["bugLines"]) <= 2
    for b in p["bugLines"]:
        assert 1 <= b <= len(p["lines"]), f"{p['id']}: bad bugLine {b}"

    if p.get("infiniteGuard"):
        # Verify fixed runs and matches expected
        got_fixed = run_snippet(apply_fixes(p["lines"], p["fixed"]), p["call"])
        if got_fixed != p["expected"]:
            errors.append(f"{p['id']} FIXED mismatch: got {got_fixed}, expected {p['expected']}")
        # Verify buggy increases n instead of decreasing
        src_b = "\n".join(p["lines"])
        assert "n = n + 1" in src_b
        print(f"OK (guarded) {p['id']:10s} | exp={p['expected']}")
        continue

    got_buggy = run_snippet(p["lines"], p["call"], p.get("roundOutput", False))
    got_fixed = run_snippet(apply_fixes(p["lines"], p["fixed"]), p["call"], p.get("roundOutput", False))

    if got_buggy != p["actual"]:
        errors.append(f"{p['id']} BUGGY mismatch: got {got_buggy}, listed actual {p['actual']}")
    if got_fixed != p["expected"]:
        errors.append(f"{p['id']} FIXED mismatch: got {got_fixed}, listed expected {p['expected']}")
    if got_buggy == got_fixed:
        errors.append(f"{p['id']} NO DIFFERENCE between buggy and fixed!")

    # For Boss (2 bugs), also confirm fixing only ONE line STILL fails!
    if len(p["bugLines"]) == 2 and len(p["fixed"]) == 2:
        keys = list(p["fixed"].keys())
        try:
            only_a = run_snippet(apply_fixes(p["lines"], {keys[0]: p["fixed"][keys[0]]}), p["call"])
            only_b = run_snippet(apply_fixes(p["lines"], {keys[1]: p["fixed"][keys[1]]}), p["call"])
            if only_a == p["expected"] or only_b == p["expected"]:
                errors.append(f"{p['id']} BOSS single-fix already passes! only_a={only_a}, only_b={only_b}, exp={p['expected']}")
        except Exception as e:
            print(f"  note {p['id']} single-fix raised {type(e).__name__}: {e}")

    print(f"OK {p['id']:10s} | act={got_buggy} | exp={got_fixed}")

print(f"\nTotal puzzles: {len(PUZZLES)} | Errors: {len(errors)}")
for e in errors:
    print("  ERR:", e)

if errors:
    raise SystemExit(1)

os.makedirs("scripts", exist_ok=True)
with open("scripts/verified_puzzles.json", "w", encoding="utf-8") as f:
    json.dump(PUZZLES, f, indent=2)
print("Saved scripts/verified_puzzles.json")

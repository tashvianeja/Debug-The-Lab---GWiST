# Bluff rounds: snippets that look suspicious but are correct. The right move is Ship to Prod.
# Each one runs against its shown example and extra checks, so "no bug" is tested and not just claimed.
import json, os

# (id, title, what looks wrong, code, call shown, expected, extra checks, explanation, incident)
C = [
# basics
("ok-basics-1", "Even Steven", "range() stop value", """def evens_below(n):
    out = []
    for i in range(0, n, 2):
        out.append(i)
    return out""", "evens_below(6)", "[0, 2, 4]", [("evens_below(1)", "[0]"), ("evens_below(7)", "[0, 2, 4, 6]")],
 "range(0, n, 2) stops before n, which is what \"below n\" means.", "The team added a + 1 to be safe, and seat 6 on a 6-seat bus was sold twice."),
("ok-basics-2", "Last Digit", "% instead of //", """def last_digit(n):
    base = 10
    digit = n % base
    return digit""", "last_digit(472)", "2", [("last_digit(10)", "0"), ("last_digit(7)", "7")],
 "The remainder after dividing by 10 is the last digit, so % is right.", "A nervous rewrite with // sent every bank OTP to the wrong half of the country."),
("ok-basics-3", "Box Office", "// in a money function", """def full_boxes(items, size):
    boxes = items // size
    left = items - boxes * size
    return (boxes, left)""", "full_boxes(17, 5)", "(3, 2)", [("full_boxes(10, 5)", "(2, 0)"), ("full_boxes(3, 5)", "(0, 3)")],
 "Only whole boxes count, so floor division is right and the leftovers are kept.", "Someone switched to / and the warehouse spent a week looking for 0.4 of a box."),
("ok-basics-4", "Cold Start", "Starts from nums[0]", """def coldest(temps):
    low = temps[0]
    for t in temps:
        if t < low:
            low = t
    return low""", "coldest([-3, 4, -9])", "-9", [("coldest([5])", "5"), ("coldest([7, 8])", "7")],
 "Starting from the first reading works for negative temperatures too. Starting from 0 would not.", "A reviewer changed the start to 0 and the freezer alarm slept through a heatwave of melted ice cream."),
("ok-basics-5", "Clock Math", "Precedence of * and +", """def to_minutes(h, m):
    total = h * 60 + m
    return total""", "to_minutes(2, 15)", "135", [("to_minutes(0, 5)", "5"), ("to_minutes(1, 0)", "60")],
 "* runs before +, so the hours are converted first without brackets.", "Four engineers debated adding brackets until the meeting about meetings started late."),
# conditions
("ok-conditions-1", "Night Shift", "or with a time range", """def is_night(hour):
    late = hour >= 22
    early = hour < 6
    return late or early""", "is_night(23)", "True", [("is_night(3)", "True"), ("is_night(6)", "False"), ("is_night(12)", "False")],
 "Night wraps past midnight, so an hour is late or early, never both.", "Changing or to and abolished night, and the owls filed a complaint."),
("ok-conditions-2", "Entry Pass", "not on both sides", """def is_blocked(paid, invited):
    if not paid and not invited:
        return True
    return False""", "is_blocked(False, True)", "False", [("is_blocked(False, False)", "True"), ("is_blocked(True, False)", "False")],
 "You are blocked only when you have neither, so and is right.", "An extra or locked the band out of its own concert."),
("ok-conditions-3", "Grade Ladder", "Order of the branches", """def grade(score):
    if score < 40:
        return 'F'
    elif score < 70:
        return 'C'
    return 'A'""", "grade(70)", "'A'", [("grade(40)", "'C'"), ("grade(39)", "'F'"), ("grade(95)", "'A'")],
 "With < checks, going from smallest to largest is the right order. 70 fails both and gets an A.", "The branches were flipped for neatness and the whole class got an F, including the teacher."),
("ok-conditions-4", "Leap of Faith", "Mixed and / or", """def is_leap(year):
    by_four = year % 4 == 0
    century = year % 100 == 0
    return by_four and not century or year % 400 == 0""", "is_leap(1900)", "False", [("is_leap(2000)", "True"), ("is_leap(2024)", "True"), ("is_leap(2023)", "False")],
 "and runs before or, so this reads as (divisible by 4 and not a century) or divisible by 400.", "A cleanup deleted February 29 and everyone's gym membership renewed a day early."),
("ok-conditions-5", "Free Ride", "Two separate ifs", """def fare(age, student):
    price = 40
    if age < 5:
        price = 0
    if student:
        price = price // 2
    return price""", "fare(20, True)", "20", [("fare(3, False)", "0"), ("fare(3, True)", "0"), ("fare(30, False)", "40")],
 "Both rules can apply at once, and half of 0 is still 0, so elif isn't needed.", "The metro froze its fares for a month while two ifs were investigated for loitering."),
# loops
("ok-loops-1", "First Responder", "return inside the loop", """def first_negative(nums):
    for x in nums:
        if x < 0:
            return x
    return None""", "first_negative([4, -2, -7])", "-2", [("first_negative([1, 2])", "None"), ("first_negative([])", "None")],
 "The return sits inside the if, so it only stops at a real match.", "The early return was removed and the fire brigade was sent to the last fire first."),
("ok-loops-2", "Fresh Page", "Reset inside the loop", """def row_sums(grid):
    out = []
    for row in grid:
        total = 0
        for x in row:
            total += x
        out.append(total)
    return out""", "row_sums([[1, 2], [5]])", "[3, 5]", [("row_sums([])", "[]"), ("row_sums([[], [4]])", "[0, 4]")],
 "total has to restart for every row, so it belongs inside the outer loop.", "The reset was moved up a line and one customer got billed for the entire street."),
("ok-loops-3", "Half Life", "while loop that shrinks", """def halvings(n):
    steps = 0
    while n > 1:
        n = n // 2
        steps += 1
    return steps""", "halvings(9)", "3", [("halvings(1)", "0"), ("halvings(8)", "3"), ("halvings(2)", "1")],
 "n shrinks every time (9, 4, 2, 1), so the loop always ends.", "The on-call engineer killed a loop that was one step from done, twelve times."),
("ok-loops-4", "Copycat", "Removing while looping", """def drop_zeros(nums):
    for x in nums[:]:
        if x == 0:
            nums.remove(x)
    return nums""", "drop_zeros([0, 0, 1])", "[1]", [("drop_zeros([0, 5, 0, 0])", "[5]"), ("drop_zeros([])", "[]")],
 "nums[:] is a copy, so removing from nums can't make the loop skip anything.", "Someone deleted a harmless [:] and the snack orders with zero snacks shipped anyway."),
("ok-loops-5", "Pair Up", "len(nums) - 1", """def count_rises(nums):
    ups = 0
    for i in range(len(nums) - 1):
        if nums[i + 1] > nums[i]:
            ups += 1
    return ups""", "count_rises([1, 3, 2, 5])", "2", [("count_rises([4])", "0"), ("count_rises([1, 2, 3])", "2")],
 "The loop looks one step ahead, so it has to stop one early.", "The - 1 was fixed and the stock dashboard crashed reading tomorrow's price."),
# strings
("ok-strings-1", "Tail End", "Negative slice", """def last_three(text):
    start = -3
    return text[start:]""", "last_three('robotics')", "'ics'", [("last_three('ab')", "'ab'"), ("last_three('')", "''")],
 "A slice from -3 to the end is the last three characters, and short words are safe too.", "A hotfix trimmed one more letter and every .com became a .co."),
("ok-strings-2", "Head Count", "get() with a default", """def tally(words):
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts""", "tally(['hi', 'yo', 'hi'])", "{'hi': 2, 'yo': 1}", [("tally([])", "{}")],
 "get(w, 0) returns the running count, or 0 for a new word.", "The default was changed to 1 and the election had more votes than people."),
("ok-strings-3", "Tidy Tag", "Chained string calls", """def make_tag(name):
    tag = name.strip().lower()
    tag = tag.replace(' ', '-')
    return '#' + tag""", "make_tag(' Lab Day ')", "'#lab-day'", [("make_tag('AI')", "'#ai'")],
 "Each result is saved back into tag, so nothing gets lost.", "The hashtag launch slipped a day because nobody trusted two dots in a row."),
("ok-strings-4", "Mirror Mirror", "Step of -1", """def is_mirror(word):
    clean = word.lower()
    return clean == clean[::-1]""", "is_mirror('Level')", "True", [("is_mirror('lab')", "False"), ("is_mirror('')", "True")],
 "[::-1] reverses the text, and lowercasing first makes L match l.", "A rewrite declared that level is not a palindrome, and three linguists resigned."),
("ok-strings-5", "Full Basket", "+= with a list", """def merge(cart, extra):
    result = cart[:]
    result += extra
    return result""", "merge(['pen'], ['ink', 'pad'])", "['pen', 'ink', 'pad']", [("merge([], ['a'])", "['a']"), ("(lambda c: (merge(c, ['x']), c))(['a'])", "(['a', 'x'], ['a'])")],
 "+= adds each item, and the copy keeps the original cart unchanged.", "Checkout was rolled back and shoppers paid for carts inside carts inside carts."),
# algorithms
("ok-algorithms-1", "Phone Book", "hi = len(nums) - 1", """def bsearch(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1""", "bsearch([3, 6, 9, 12], 12)", "3", [("bsearch([3, 6, 9], 3)", "0"), ("bsearch([], 1)", "-1"), ("bsearch([1, 3], 2)", "-1")],
 "With hi on the last index, lo <= hi is the matching condition, so both ends get checked.", "Search was replaced with reading every row, and page one now loads by Thursday."),
("ok-algorithms-2", "Podium", "Index 1 after sorting", """def runner_up(scores):
    ranked = sorted(scores, reverse=True)
    return ranked[1]""", "runner_up([40, 90, 70])", "70", [("runner_up([1, 2])", "1")],
 "Highest score first means index 1 is second place.", "An off-by-one panic gave the silver medal to the photographer."),
("ok-algorithms-3", "Nesting Instinct", "Recursion ending at 0", """def rec_sum(nums):
    if not nums:
        return 0
    return nums[0] + rec_sum(nums[1:])""", "rec_sum([4, 1, 5])", "10", [("rec_sum([])", "0"), ("rec_sum([7])", "7")],
 "An empty list adds nothing, so 0 is the right base case for a sum.", "The base case was changed to 1 and everyone's salary went up by one rupee per meeting."),
("ok-algorithms-4", "Trading Places", "Swap on one line", """def bubble_pass(nums):
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            nums[i], nums[i + 1] = nums[i + 1], nums[i]
    return nums""", "bubble_pass([5, 1, 4])", "[1, 4, 5]", [("bubble_pass([1])", "[1]"), ("bubble_pass([3, 2, 1])", "[2, 1, 3]")],
 "Python works out the right side first, so a one-line swap loses nothing.", "A careful temp variable was added backwards and two rival CEOs swapped inboxes."),
("ok-algorithms-5", "Close Encounter", "lo < hi", """def has_pair(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return True
        elif s < target:
            lo += 1
        else:
            hi -= 1
    return False""", "has_pair([1, 3, 8], 6)", "False", [("has_pair([1, 3, 8], 11)", "True"), ("has_pair([1, 3, 8], 9)", "True")],
 "lo < hi stops 3 from pairing with itself, so 6 is correctly not found.", "The dating app matched thousands of users with themselves, and half said yes."),
# ml
("ok-ml-1", "Average Joe", "sum / len", """def mean(nums):
    total = sum(nums)
    n = len(nums)
    return round(total / n, 2)""", "mean([1, 2, 2])", "1.67", [("mean([5])", "5.0"), ("mean([2, 4])", "3.0")],
 "The total over the count is the mean, and / keeps the decimals.", "The average was peer reviewed until it was no longer average."),
("ok-ml-2", "Downhill Run", "Minus in the update", """def step(w, grad, lr):
    delta = lr * grad
    return round(w - delta, 2)""", "step(1.0, -2.0, 0.5)", "2.0", [("step(1.0, 2.0, 0.5)", "0.0")],
 "Subtracting a negative gradient makes w go up, which is the downhill direction here.", "The sign was flipped and the chatbot learned to be wrong with confidence."),
("ok-ml-3", "Level Field", "hi - lo below", """def minmax(x, lo, hi):
    span = hi - lo
    return round((x - lo) / span, 2)""", "minmax(5, 0, 20)", "0.25", [("minmax(0, 0, 20)", "0.0"), ("minmax(20, 10, 20)", "1.0")],
 "The distance from lo over the full span is min-max scaling.", "The slider was corrected and volume 11 became the new minimum."),
("ok-ml-4", "Train Only", "Uses only part of the data", """def center(data, cut):
    train = data[:cut]
    mean = sum(train) / len(train)
    return [x - mean for x in data]""", "center([2, 4, 9], 2)", "[-1.0, 1.0, 6.0]", [("center([1, 1], 1)", "[0.0, 0.0]")],
 "The mean comes only from training data and is applied to everything, so nothing leaks.", "The model was shown the exam answers, scored 100%, and failed its first customer."),
("ok-ml-5", "Hit Rate", "tp + fn below", """def recall(tp, fn):
    actual = tp + fn
    return round(tp / actual, 2)""", "recall(6, 2)", "0.75", [("recall(1, 0)", "1.0"), ("recall(0, 5)", "0.0")],
 "Recall divides the hits by everything that was really positive, which is tp + fn.", "The spam filter swapped formulas and arrested your grandmother's birthday email."),
# boss
("ok-boss-1", "Clean Sweep", "Two filters in a row", """def avg_passing(scores):
    passed = [s for s in scores if s >= 50]
    if not passed:
        return 0
    return round(sum(passed) / len(passed), 2)""", "avg_passing([20, 50, 70])", "60.0", [("avg_passing([10])", "0"), ("avg_passing([])", "0")],
 "It averages only the scores that passed, and the empty case is handled first.", "Two bugs were found, neither existed, and both got promoted to features."),
("ok-boss-2", "Diagonal Alley", "Grid built with a loop", """def identity(n):
    grid = [[0] * n for _ in range(n)]
    for i in range(n):
        grid[i][i] = 1
    return grid""", "identity(2)", "[[1, 0], [0, 1]]", [("identity(1)", "[[1]]"), ("identity(0)", "[]"), ("identity(3)", "[[1, 0, 0], [0, 1, 0], [0, 0, 1]]")],
 "The comprehension makes a new row each time, so the rows aren't shared.", "The seating chart was refactored and all 300 guests were given seat 1."),
("ok-boss-3", "Golden Spiral", "Two base cases", """def fib(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)""", "fib(6)  # 0, 1, 1, 2, 3, 5, 8", "8", [("fib(0)", "0"), ("fib(1)", "1"), ("fib(2)", "1")],
 "Both base cases are needed because each call looks back two steps.", "One base case was removed and the server is still counting rabbits."),
("ok-boss-4", "Coupon Season", ">= with a discount", """def checkout(prices):
    total = sum(prices)
    if total >= 100:
        total = total * 0.8
    return round(total, 2)""", "checkout([60, 40])  # 20% off orders >= 100", "80.0", [("checkout([50])", "50"), ("checkout([200])", "160.0")],
 "Exactly 100 qualifies, and paying 0.8 of the price is 20% off.", "The discount was double-checked, then doubled, and the shop now pays its customers."),
("ok-boss-5", "Case Closed", "lower() and get()", """def count_letters(text):
    counts = {}
    for ch in text:
        key = ch.lower()
        counts[key] = counts.get(key, 0) + 1
    return counts""", "count_letters('AaB')", "{'a': 2, 'b': 1}", [("count_letters('')", "{}"), ("count_letters('zZz')", "{'z': 3}")],
 "The lowercase key is saved and then used for both reading and writing.", "The launch was blocked by a bug hunt that found only the hunter's own typo."),
]

LABS = ["basics", "conditions", "loops", "strings", "algorithms", "ml", "boss"]
errors, out = [], []
for pid, title, trap, code, call, expected, checks, why, incident in C:
    for expr, want in [(call, expected)] + checks:
        ns = {}
        exec(code, ns)
        got = repr(eval(expr.split("  #")[0], ns))
        if got != want:
            errors.append(f"{pid}: {expr} gave {got}, expected {want}")
    out.append({"level": LABS.index(pid.split("-")[1]), "id": pid, "title": title, "concept": trap,
                "lines": code.split("\n"), "bugLines": [], "fixed": {}, "call": call.split("  #")[0], "input": call,
                "expected": expected, "actual": expected, "explanation": why, "incident": incident})

print(f"Bluff total: {len(out)} | Errors: {len(errors)}")
for e in errors:
    print("  ERR:", e)
if errors:
    raise SystemExit(1)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verified_clean.json")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, indent=2)

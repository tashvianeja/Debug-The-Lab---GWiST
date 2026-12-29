# Set F: traps the earlier sets don't cover, plus more bluffs.
# Every buggy snippet is run as shown and again with its fix. "Shown" and "Expected" must both match.
import json, os

LABS = ["basics", "conditions", "loops", "strings", "algorithms", "ml", "boss"]

# (id, title, bug type, code, {line: fixed line}, call, expected, shown, explanation, incident)
F = [
# basics
("f-basics-1", "Split the Bill", "Rounding too early", """def per_person(total, people):
    share = round(total / people)
    tip = share * 0.1
    return round(share + tip, 2)""", {2: "    share = total / people"}, "per_person(50, 4)", "13.75", "13.2",
 "round() ran before the tip was added, so 12.5 became 12. Keep full precision and round once at the end.", "The restaurant lost 55 paise a head and blamed the paneer."),
("f-basics-3", "Room Tour", "Wrong unit", """def tour_hours(rooms, minutes):
    total = rooms * minutes
    hours = total / 100
    return hours""", {3: "    hours = total / 60"}, "tour_hours(6, 20)", "2.0", "1.2",
 "An hour has 60 minutes, not 100.", "The museum tour ended in the gift shop's broom cupboard, 48 minutes ahead of the guide."),
("f-basics-4", "Pizza Night", "Rounded down", """def pizzas(people, slices_each):
    slices = people * slices_each
    boxes = slices // 8
    return boxes""", {3: "    boxes = (slices + 7) // 8"}, "pizzas(5, 3)", "2", "1",
 "// rounds down, so 15 slices got one 8-slice pizza. Adding 7 first rounds up.", "Five people, one pizza, and a friendship group that now communicates through lawyers."),
("f-basics-5", "Minus Touch", "Extra minus sign", """def square(n):
    result = n ** 2
    return result
def negate_square(n):
    return -square(-n) * -1""", {5: "    return -square(n)"}, "negate_square(3)", "-9", "9",
 "The extra * -1 flips the sign back, so the answer is positive again.", "The freezer display said 9 degrees, and the ice cream believed it."),
("f-basics-6", "Round Trip", "Missing factor", """def trip_cost(km, per_km):
    one_way = km * per_km
    toll = 50
    both = one_way + toll * 2
    return both""", {4: "    both = (one_way + toll) * 2"}, "trip_cost(100, 5)", "1100", "600",
 "Only the toll was doubled. The brackets must cover the whole one-way cost.", "The cab company paid drivers to go but never to come back, and Goa is now full of them."),
("f-basics-7", "Clock Wrap", "Missing %", """def add_hours(now, extra):
    later = now + extra
    return later""", {3: "    return later % 24"}, "add_hours(22, 5)", "3", "27",
 "22 + 5 runs past midnight. % 24 wraps the result back onto the clock.", "The alarm was set for 27 o'clock, and the pilot slept beautifully."),
("f-basics-9", "Middle Seat", "Wrong midpoint", """def middle(low, high):
    gap = high - low
    mid = gap // 2
    return mid""", {3: "    mid = low + gap // 2"}, "middle(10, 20)", "15", "5",
 "Half the gap is a distance. It has to be added to low to become a position.", "The middle seat was assigned to row 5 of a plane that starts at row 10, so somebody is on the wing."),
("f-basics-10", "Old Champion", "Updated in the wrong order", """def update(best, new):
    old = best
    best = max(best, new)
    gain = best - best
    return gain""", {4: "    gain = best - old"}, "update(40, 55)", "15", "0",
 "best was subtracted from itself, which is always 0. The saved copy in old was never used.", "Every athlete's improvement was zero, including the one who learned to fly."),
# conditions
("f-cond-1", "Text Weights", "Comparing text, not numbers", """def heavier(a, b):
    if a > b:
        return a
    return b""", {2: "    if int(a) > int(b):"}, "heavier('9', '10')", "'10'", "'9'",
 "As text, '9' comes after '1', so '9' > '10'. Convert to int before comparing.", "The lift let in a 9 tonne truck because it looked lighter than 10 kilos of rice."),
("f-cond-2", "Yes Man", "or with a bare value", """def is_yes(answer):
    if answer == 'y' or 'yes':
        return True
    return False""", {2: "    if answer == 'y' or answer == 'yes':"}, "is_yes('no')", "False", "True",
 "'yes' on its own always counts as true, so the check never fails. Compare answer both times.", "Everyone who typed no was subscribed to a goat."),
("f-cond-3", "Penny Off", "Exact match on decimals", """def paid_in_full(parts, price):
    paid = sum(parts)
    return paid == price""", {3: "    return abs(paid - price) < 0.01"}, "paid_in_full([0.1, 0.2], 0.3)", "True", "False",
 "0.1 + 0.2 is 0.30000000000000004 in binary, so == fails. Allow a tiny gap.", "A customer was chased across two states for 0.00000000000000004 rupees."),
("f-cond-4", "Zero Hero", "0 treated as missing", """def show_score(score):
    if not score:
        return 'absent'
    return str(score)""", {2: "    if score is None:"}, "show_score(0)", "'0'", "'absent'",
 "not 0 is True, so a real score of 0 looked missing. Check for None instead.", "The students who tried and got zero were marked absent, and demanded their attendance back."),
("f-cond-5", "Triangle Test", "Missing check", """def is_triangle(a, b, c):
    first = a + b > c
    second = b + c > a
    return first and second""", {4: "    return first and second and a + c > b"}, "is_triangle(1, 5, 2)", "False", "True",
 "All three pairs must beat the third side. 1 + 2 is less than 5, and that pair was never checked.", "The bridge had a triangle that met everywhere except the middle."),
("f-cond-6", "Traffic Light", "Wrong default", """def action(light):
    if light == 'green':
        return 'go'
    if light == 'yellow':
        return 'slow'
    return 'go'""", {6: "    return 'stop'"}, "action('red')", "'stop'", "'go'",
 "Red falls through to the last line, which should be the safe choice.", "Four self-driving cars met at one crossing and are now one self-driving sculpture."),
("f-cond-7", "Tie Breaker", "Ties ignored", """def winner(a, b):
    if a >= b:
        return 'A'
    elif a == b:
        return 'draw'
    return 'B'""", {2: "    if a > b:"}, "winner(2, 2)", "'draw'", "'A'",
 "a >= b catches the tie before the draw check can run.", "Team A won every draw for a season and Team B learned chess."),
("f-cond-9", "Seat Belt", "Condition on the wrong thing", """def can_start(speed, belts, people):
    all_in = belts > 0
    parked = speed == 0
    return parked and all_in""", {2: "    all_in = belts == people"}, "can_start(0, 1, 4)", "False", "True",
 "One fastened belt was enough. The count has to match the number of people.", "The rollercoaster left with one belt fastened. It belonged to a handbag."),
# loops
("f-loops-1", "Lopsided Pairs", "zip() stops early", """def total_gap(a, b):
    gap = 0
    for x, y in zip(a, b[1:]):
        gap += abs(x - y)
    return gap""", {3: "    for x, y in zip(a, b):"}, "total_gap([1, 2, 3], [1, 2, 3])", "0", "2",
 "b[1:] shifts one list, so each x was paired with the wrong y and the last was dropped.", "Every sock was matched with its neighbour's, and the laundry called it fashion."),
("f-loops-2", "Head Count", "enumerate() starts at 0", """def rank_list(names):
    out = []
    for i, name in enumerate(names):
        out.append(f'{i}. {name}')
    return out""", {3: "    for i, name in enumerate(names, 1):"}, "rank_list(['Asha', 'Bo'])", "['1. Asha', '2. Bo']", "['0. Asha', '1. Bo']",
 "enumerate counts from 0 unless you give it a start.", "The gold medal went to first place, who was told she came zeroth."),
("f-loops-3", "Last Word", "Loop variable after the loop", """def longest(words):
    best = ''
    for w in words:
        if len(w) > len(best):
            best = w
    return w""", {6: "    return best"}, "longest(['tea', 'coffee', 'milk'])", "'coffee'", "'milk'",
 "w still holds the last word after the loop. The answer was kept in best.", "The naming contest was won by whoever emailed last."),
("f-loops-4", "Rocket Science", "Countdown direction", """def countdown(n):
    out = []
    for i in range(n, 0):
        out.append(i)
    return out""", {3: "    for i in range(n, 0, -1):"}, "countdown(3)", "[3, 2, 1]", "[]",
 "range counts up by default, so going from 3 to 0 gives nothing. It needs a step of -1.", "Mission control skipped the countdown and the astronaut was still in the car park."),
("f-loops-5", "Compound It", "Same base every time", """def grow(money, rate, years):
    total = money
    for y in range(years):
        total = money + money * rate
    return round(total, 2)""", {4: "        total = total + total * rate"}, "grow(100, 0.1, 3)", "133.1", "110.0",
 "Each year started again from the original money, so only one year of interest was kept.", "Grandma's 40 year deposit earned one year of interest and a strongly worded letter."),
("f-loops-6", "Double Booking", "Inner loop repeats pairs", """def handshakes(people):
    count = 0
    for i in range(people):
        for j in range(people):
            count += 1
    return count""", {4: "        for j in range(i + 1, people):"}, "handshakes(4)", "6", "16",
 "Everyone shook their own hand and each pair was counted twice. Starting j at i + 1 counts each pair once.", "The conference ran out of hand sanitiser before the first coffee break."),
("f-loops-7", "Skipping Stairs", "Counter changed twice", """def every_step(n):
    out = []
    i = 0
    while i < n:
        i += 1
        out.append(i)
        i += 1
    return out""", {7: ""}, "every_step(4)", "[1, 2, 3, 4]", "[1, 3]",
 "i goes up twice in each pass, so every second step is skipped.", "The staircase was installed with every other step missing. Legs of all lengths complained."),
("f-loops-8", "Savings Goal", "Checked too late", """def weeks_to(goal, weekly):
    saved = 0
    weeks = 0
    while saved <= goal:
        saved += weekly
        weeks += 1
    return weeks""", {4: "    while saved < goal:"}, "weeks_to(100, 25)", "4", "5",
 "At exactly 100 the goal is met, but <= runs the loop once more.", "The rocket was fuelled for one extra week and is still going up."),
("f-loops-9", "Odd Jobs", "continue skips the update", """def sum_odds(nums):
    total = 0
    seen = 0
    for x in nums:
        if x % 2 == 0:
            seen += 1
            continue
        total += seen
    return total""", {8: "        total += x"}, "sum_odds([1, 2, 3, 4])", "4", "1",
 "The loop added the number of evens seen so far instead of the odd number itself.", "Overtime was paid by the number of colleagues who had already gone home."),
# strings
("f-str-2", "Trim Trouble", "strip() takes letters, not words", """def file_name(path):
    name = path.strip('.txt')
    return name""", {2: "    name = path.removesuffix('.txt')"}, "file_name('text.txt')", "'text'", "'e'",
 "strip('.txt') removes any of the characters . t x from both ends. removesuffix takes off the exact ending.", "Every file called text became e, and e is now 400 gigabytes."),
("f-str-3", "Shared Shelf", "Copies of one list", """def make_grid(rows, cols):
    row = [0] * cols
    grid = [row] * rows
    grid[0][0] = 1
    return grid""", {3: "    grid = [list(row) for _ in range(rows)]"}, "make_grid(2, 2)", "[[1, 0], [0, 0]]", "[[1, 0], [1, 0]]",
 "[row] * rows repeats the same list, so changing one row changes them all.", "One tenant painted a door blue and the whole building woke up blue."),
("f-str-4", "Number Order", "Sorting numbers as text", """def in_order(items):
    ranked = sorted(items)
    return ranked""", {2: "    ranked = sorted(items, key=int)"}, "in_order(['10', '9', '2'])", "['2', '9', '10']", "['10', '2', '9']",
 "Text sorts one character at a time, so '10' comes before '2'. Sort by the number instead.", "Platform 10 was built between 1 and 2, and only one owl found it."),
("f-str-5", "Palindrome Party", "Spaces and capitals left in", """def is_palindrome(text):
    clean = text.lower()
    flipped = clean[::-1]
    return clean == flipped""", {2: "    clean = text.lower().replace(' ', '')"}, "is_palindrome('Never odd or even')", "True", "False",
 "The spaces fall in different places when the text is reversed, so they must be removed first.", "The palindrome club refused its own motto at the door."),
("f-str-7", "Initial Reaction", "Wrong slice", """def initials(name):
    out = ''
    for part in name.split():
        out += part[:-1]
    return out""", {4: "        out += part[0]"}, "initials('Ada Lovelace')", "'AL'", "'AdLovelac'",
 "part[:-1] is everything except the last letter. The first letter is part[0].", "Monogrammed towels arrived saying AdLovelac, and she kept them out of spite."),
("f-str-8", "Phone Book", "Keys and values mixed up", """def owner_of(book, number):
    for name, digits in book.items():
        if digits == number:
            return digits
    return None""", {4: "            return name"}, "owner_of({'Mia': '12'}, '12')", "'Mia'", "'12'",
 "The number was found, but the function handed the number back instead of the name.", "Caller ID announced that 98 was calling on behalf of 98."),
("f-str-9", "Censor Bar", "Only the last change kept", """def hide(text, words):
    out = text
    for w in words:
        out = text.replace(w, '*')
    return out""", {4: "        out = out.replace(w, '*')"}, "hide('tea and cake', ['tea', 'cake'])", "'* and *'", "'tea and *'",
 "Each pass started again from the original text, so only the last word stayed hidden.", "The secret recipe was published with only the salt redacted."),
("f-str-10", "Missing Middle", "Key error hidden by a default", """def stock(shelf, item):
    count = shelf.get(item, 1)
    return count""", {2: "    count = shelf.get(item, 0)"}, "stock({'pen': 3}, 'ink')", "0", "1",
 "An item that isn't on the shelf has 0 in stock. The default of 1 invented one.", "The shop sold one unicorn to every customer who asked."),
# algorithms
("f-algo-1", "Common Ground", "Wrong pair in gcd", """def gcd(a, b):
    while b:
        a, b = b, a // b
    return a""", {3: "        a, b = b, a % b"}, "gcd(12, 8)", "4", "8",
 "Euclid's method carries the remainder forward, not the quotient.", "The tiles were cut to the greatest common mistake."),
("f-algo-2", "Sliding Scale", "Window never slides", """def best_window(nums, k):
    total = sum(nums[:k])
    best = total
    for i in range(k, len(nums)):
        total += nums[i]
        best = max(best, total)
    return best""", {5: "        total += nums[i] - nums[i - k]"}, "best_window([4, 1, 5, 2], 2)", "7", "12",
 "A new number joins the window but the oldest never leaves, so it keeps growing.", "The weekly step count included every step since birth."),
("f-algo-3", "Merge Conflict", "Leftovers dropped", """def merge(a, b):
    out = []
    while a and b:
        src = a if a[0] < b[0] else b
        out.append(src[0])
        if out[-1] in a: a = a[1:]
        else: b = b[1:]
    return out""", {8: "    return out + a + b"}, "merge([1, 4], [2, 9])", "[1, 2, 4, 9]", "[1, 2, 4]",
 "The loop stops when one list is empty. Whatever is left in the other still has to be added.", "Two queues became one, and the last person in line is still in the car park."),
("f-algo-4", "Bubble Trouble", "One pass only", """def bubble(nums):
    a = list(nums)
    for end in range(1):
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
    return a""", {3: "    for end in range(len(a)):"}, "bubble([3, 2, 1])", "[1, 2, 3]", "[2, 1, 3]",
 "One pass only moves the largest number to the end. It takes one pass per item.", "The bookshelf was alphabetical from Z onwards."),
("f-algo-5", "Two Sum", "Uses the same item twice", """def has_pair(nums, target):
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            if nums[i] + nums[j] == target:
                return True
    return False""", {3: "        for j in range(i + 1, len(nums)):"}, "has_pair([5, 1], 10)", "False", "True",
 "j starts at i, so 5 was paired with itself.", "The dating app matched everyone with themselves and got five star reviews."),
("f-algo-6", "Stack Overflow", "Closing bracket not matched", """def balanced(text):
    depth = 0
    for ch in text:
        depth += 1 if ch == '(' else -1
        if depth < 0:
            return False
    return True""", {7: "    return depth == 0"}, "balanced('(()')", "False", "True",
 "Brackets that are opened and never closed leave depth above 0 at the end.", "A single open bracket swallowed the rest of the contract, including the signatures."),
("f-algo-7", "Prefix Panic", "Prefix sum off by one", """def range_sum(nums, lo, hi):
    pre = [0]
    for x in nums:
        pre.append(pre[-1] + x)
    return pre[hi] - pre[lo]""", {5: "    return pre[hi + 1] - pre[lo]"}, "range_sum([1, 2, 3], 1, 2)", "5", "2",
 "pre starts with an extra 0, so the total up to index hi is stored at hi + 1.", "The electricity bill left out today, every day, forever."),
("f-algo-8", "Staircase", "Wrong recurrence", """def ways(n):
    a, b = 1, 2
    for _ in range(n - 1):
        a, b = b, a + a
    return a""", {4: "        a, b = b, a + b"}, "ways(4)", "5", "4",
 "You reach a step from the one below or the one below that, so the next count is a + b.", "The architect counted one route too few and walled someone in."),
("f-algo-9", "Quick Sorted", "Equal items lost", """def quick(a):
    if len(a) < 2:
        return a
    p = a[0]
    low = [x for x in a if x < p]
    high = [x for x in a if x > p]
    return quick(low) + [p] + quick(high)""", {6: "    high = [x for x in a[1:] if x >= p]"}, "quick([2, 1, 2])", "[1, 2, 2]", "[1, 2]",
 "Numbers equal to the pivot are in neither list, so duplicates disappear.", "The guest list was sorted, and only one Rahul was let in."),
# ml
("f-ml-1", "Soft Max", "Not normalised", """def softmax(scores):
    e = 2.718
    exps = [e ** s for s in scores]
    total = max(exps)
    return [round(x / total, 2) for x in exps]""", {4: "    total = sum(exps)"}, "softmax([1, 1])", "[0.5, 0.5]", "[1.0, 1.0]",
 "Probabilities must add up to 1, so divide by the sum and not the largest value.", "The weather app was 100% sure of rain and 100% sure of sun, and it was right."),
("f-ml-2", "Best Guess", "max() instead of its position", """def predict(probs):
    best = max(probs)
    label = round(best)
    return label""", {3: "    label = probs.index(best)"}, "predict([0.1, 0.2, 0.7])", "2", "1",
 "The class is the position of the highest probability, not the probability itself.", "The vet's app diagnosed every pet as 0.7 of a cat."),
("f-ml-3", "Harmonic Mix-up", "Average instead of F1", """def f1(precision, recall):
    both = precision + recall
    if both == 0:
        return 0.0
    score = both / 2
    return round(score, 2)""", {5: "    score = 2 * precision * recall / both"}, "f1(1.0, 0.2)", "0.33", "0.6",
 "F1 is 2 * P * R / (P + R). A plain average hides how bad the weaker number is.", "A detector that missed four fires in five was given a solid pass and a plaque."),
("f-ml-4", "Sigmoid Slip", "Sign in the exponent", """def sigmoid(z):
    e = 2.718
    bottom = 1 + e ** z
    return round(1 / bottom, 2)""", {3: "    bottom = 1 + e ** -z"}, "sigmoid(2)", "0.88", "0.12",
 "The formula is 1 / (1 + e ** -z). Without the minus sign, confident yes becomes confident no.", "The smoke alarm stayed calm during the fire and panicked about toast."),
("f-ml-5", "One Hot Mess", "Wrong position", """def one_hot(label, size):
    row = [0] * size
    row[size - 1] = 1
    return row""", {3: "    row[label] = 1"}, "one_hot(0, 3)", "[1, 0, 0]", "[0, 0, 1]",
 "The 1 belongs at the label's position. This always marked the last class.", "The fruit sorter labelled everything mango, and nobody complained until the onions."),
("f-ml-6", "Cosine Crime", "Missing square root", """def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b)
    return round(dot / (na * nb), 2)""", {4: "    nb = sum(y * y for y in b) ** 0.5"}, "cosine([3, 4], [3, 4])", "1.0", "0.2",
 "Both lengths need the square root. Identical vectors should score exactly 1.", "The plagiarism checker found a copied essay only 20% similar to itself."),
("f-ml-8", "Heavy Weights", "Penalty has the wrong sign", """def loss_with_penalty(loss, weights):
    rate = 0.1
    size = sum(w * w for w in weights)
    return round(loss - rate * size, 2)""", {4: "    return round(loss + rate * size, 2)"}, "loss_with_penalty(1.0, [3, 1])", "2.0", "0.0",
 "Regularisation adds a cost for big weights. Subtracting it rewards them instead.", "The model was paid to put on weight and broke the server rack."),
("f-ml-9", "Outlier Alert", "Median of unsorted data", """def median(values):
    ranked = list(values)
    mid = len(ranked) // 2
    return ranked[mid]""", {2: "    ranked = sorted(values)"}, "median([9, 1, 5])", "5", "1",
 "The median is the middle of the sorted values, not of the order they arrived in.", "The average house price was decided by whoever filled in the form second."),
("f-ml-10", "Percent Sign", "Error divided by the guess", """def percent_off(real, guess):
    gap = abs(real - guess)
    return round(100 * gap / guess, 1)""", {3: "    return round(100 * gap / real, 1)"}, "percent_off(50, 100)", "100.0", "50.0",
 "Percentage error compares the gap with the real value, not with the guess.", "The forecast was twice too high and reported itself as only half wrong."),
# boss
("f-boss-1", "Leaky Bucket", "2 bugs: sign + reset", """def fill(bucket, drops, size):
    lost = 0
    for d in drops:
        bucket += d
        if bucket > size:
            lost += size - bucket
            bucket = 0
    return (bucket, lost)""", {6: "            lost += bucket - size", 7: "            bucket = size"}, "fill(0, [4, 9, 3], 10)", "(10, 6)", "(3, -3)",
 "The spill is bucket - size, not the other way round. An overflowing bucket stays full and doesn't empty.", "The dam emptied itself each time it was full, which the village noticed."),
("f-boss-2", "Night Bus", "2 bugs: wrap + count", """def buses(start, end, every):
    count = 0
    span = end - start
    t = 0
    while t < span:
        count += 1
        t += every
    return count""", {3: "    span = (end - start) % 24", 5: "    while t <= span:"}, "buses(22, 2, 2)", "3", "0",
 "The trip crosses midnight, so the span needs % 24. The bus at the end time counts too, so use <=.", "The night bus ran at every hour except night."),
("f-boss-3", "Podium Finish", "2 bugs: direction + slice", """def podium(scores):
    ranked = sorted(scores.items(), key=lambda kv: kv[1])
    names = [name for name, _ in ranked]
    return names[1:3]""", {2: "    ranked = sorted(scores.items(), key=lambda kv: -kv[1])", 4: "    return names[:3]"}, "podium({'A': 5, 'B': 9, 'C': 7, 'D': 1})", "['B', 'C', 'A']", "['A', 'C']",
 "Highest scores come first, so negate the key. The top three are names[:3], since the slice starts at 0.", "Gold went to nobody, and the slowest runner thanked her family."),
("f-boss-4", "Vote Count", "2 bugs: spaces + default", """def tally(votes):
    counts = {}
    for v in votes:
        name = v.lower()
        counts[name] = counts.get(name, 1) + 1
    return counts""", {4: "        name = v.lower().strip()", 5: "        counts[name] = counts.get(name, 0) + 1"}, "tally(['Mia', 'mia '])", "{'mia': 2}", "{'mia': 2, 'mia ': 2}",
 "Extra spaces made a second Mia, and a default of 1 gave every name a free vote.", "Turnout was 200% and the space bar won a seat."),
("f-boss-5", "Learning Curve", "2 bugs: sign + stale weight", """def train(w, target, steps):
    start = w
    for _ in range(steps):
        grad = 2 * (start - target)
        w = w + 0.25 * grad
    return w""", {4: "        grad = 2 * (w - target)", 5: "        w = w - 0.25 * grad"}, "train(0, 8, 2)", "6.0", "-8.0",
 "The gradient must use the current w, and the step goes against it, so subtract.", "The robot learned to walk confidently, backwards, into the sea."),
("f-boss-6", "Spiral Stairs", "2 bugs: base case + step", """def digits_sum(n):
    if n < 10:
        return 0
    last = n % 10
    return last + digits_sum(n // 100)""", {3: "        return n", 5: "    return last + digits_sum(n // 10)"}, "digits_sum(345)", "12", "5",
 "A single digit is its own sum, and // 10 removes one digit where // 100 removes two.", "The lottery checked every other digit and declared eleven winners."),
("f-boss-7", "Library Fines", "2 bugs: grace + cap", """def fine(days_late):
    grace = 3
    rate = 5
    owed = days_late * rate
    if days_late > grace:
        owed = max(owed, 50)
    return owed""", {4: "    owed = max(0, days_late - grace) * rate", 6: "        owed = min(owed, 50)"}, "fine(5)", "10", "50",
 "The grace days have to come off before charging, and min() is what caps a fine at 50.", "A comic returned on Friday cost more than the library."),
("f-boss-8", "Echo Server", "2 bugs: slice + separator", """def last_words(text, n):
    words = text.split()
    tail = words[:n]
    return ''.join(tail)""", {3: "    tail = words[-n:]", 4: "    return ' '.join(tail)"}, "last_words('ship it on friday', 2)", "'on friday'", "'shipit'",
 "words[:n] takes the first words, not the last, and joining on '' removes the spaces.", "The emergency broadcast said shipit, so they did."),
]
# (id, title, what looks wrong, code, call shown, expected, extra checks, explanation, incident)
C = [
("ok-basics-6", "Round Up", "Strange + and - 1", """def pages(items, per_page):
    full = items + per_page - 1
    return full // per_page""", "pages(11, 5)", "3", [("pages(10, 5)", "2"), ("pages(1, 5)", "1"), ("pages(0, 5)", "0")],
 "Adding per_page - 1 before // is a standard way to round up.", "A tidy-minded editor removed the - 1 and every book gained a blank last page. Critics loved it."),
("ok-basics-7", "Swap Shop", "Swap with no spare variable", """def swap(a, b):
    a, b = b, a
    return (a, b)""", "swap(1, 2)", "(2, 1)", [("swap('x', 'y')", "('y', 'x')")],
 "The right side is worked out first, so both values are safe.", "Someone added a temp variable for safety, and it has since been promoted to manager."),
("ok-basics-8", "Backwards Clock", "% with a negative number", """def hours_ago(now, back):
    then = now - back
    return then % 24""", "hours_ago(2, 5)", "21", [("hours_ago(10, 3)", "7"), ("hours_ago(0, 24)", "0")],
 "In Python, -3 % 24 is 21, so % wraps backwards past midnight too.", "An extra if for negative hours created a 25th hour, and management scheduled a meeting in it."),
("ok-conditions-6", "Empty Handed", "if with a bare list", """def first_or_none(items):
    if items:
        return items[0]
    return None""", "first_or_none([])", "None", [("first_or_none([0, 1])", "0"), ("first_or_none(['a'])", "'a'")],
 "An empty list counts as false, so items[0] is never reached when there is nothing there.", "The rewrite checked items[0] first and crashed the vending machine whenever it was empty."),
("ok-conditions-7", "In Between", "Chained comparison", """def in_range(x, low, high):
    ok = low <= x < high
    return ok""", "in_range(10, 0, 10)", "False", [("in_range(0, 0, 10)", "True"), ("in_range(9, 0, 10)", "True"), ("in_range(-1, 0, 10)", "False")],
 "Python allows low <= x < high, and leaving out the top end is the usual convention.", "The top end was let in as a favour, and floor 10 of a 10 floor building opened onto the sky."),
("ok-conditions-8", "Opposite Day", "!= between two booleans", """def lamp_on(switch_a, switch_b):
    lit = switch_a != switch_b
    return lit""", "lamp_on(True, True)", "False", [("lamp_on(True, False)", "True"), ("lamp_on(False, False)", "False")],
 "Two switches on one lamp: it is lit exactly when they differ, which is what != says.", "It was replaced with or, and the hallway has been lit since 2019."),
("ok-loops-6", "Early Bird", "else on a for loop", """def find_gap(nums):
    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1] + 1:
            return i
    else:
        return -1""", "find_gap([4, 5, 6])", "-1", [("find_gap([1, 2, 5])", "2"), ("find_gap([7])", "-1")],
 "A for loop's else runs when the loop finishes without leaving early.", "The else was deleted for being weird, and the parking sensor began finding gaps in walls."),
("ok-loops-7", "Halving Time", "Loop with no counter", """def halvings(n):
    steps = 0
    while n > 1:
        n = n // 2
        steps += 1
    return steps""", "halvings(20)", "4", [("halvings(1)", "0"), ("halvings(8)", "3"), ("halvings(0)", "0")],
 "n gets smaller every pass, so the loop always ends.", "A panicked break was added, and the tournament ended after the first round with sixteen champions."),
("ok-loops-8", "Reverse Gear", "Deleting while looping", """def drop_zeros(nums):
    a = list(nums)
    for i in range(len(a) - 1, -1, -1):
        if a[i] == 0:
            del a[i]
    return a""", "drop_zeros([0, 0, 3])", "[3]", [("drop_zeros([])", "[]"), ("drop_zeros([1, 0, 0, 2, 0])", "[1, 2]")],
 "Going from the end means deleting an item never moves the ones still to be checked.", "The loop was turned to face forwards and half the zeros escaped into the wild."),
("ok-strings-6", "Mirror Mirror", "Slice with a step of -1", """def flip_words(text):
    words = text.split()
    return ' '.join(words[::-1])""", "flip_words('ship it now')", "'now it ship'", [("flip_words('one')", "'one'"), ("flip_words('')", "''")],
 "[::-1] reverses the list of words and leaves each word alone.", "It was replaced with a loop that reversed the letters too, and the road signs said POTS."),
("ok-strings-7", "Set Dressing", "set() loses the order", """def count_unique(items):
    seen = set()
    for x in items:
        seen.add(x.lower())
    return len(seen)""", "count_unique(['Tea', 'tea', 'Jam'])", "2", [("count_unique([])", "0"), ("count_unique(['a', 'b'])", "2")],
 "Only the number of different items matters here, so losing the order is fine.", "The set was swapped for a list to keep things in order, and the zoo reported nine different same giraffes."),
("ok-strings-8", "Safe Copy", "Changes a list argument?", """def add_item(cart, item):
    new = cart[:]
    new.append(item)
    return new""", "add_item(['pen'], 'ink')", "['pen', 'ink']", [("add_item([], 'a')", "['a']")],
 "cart[:] makes a copy, so the original cart is untouched.", "The copy was removed as wasteful, and strangers began paying for each other's shopping."),
("ok-algorithms-6", "Half Price Search", "left < right", """def lowest_true(flags):
    left, right = 0, len(flags) - 1
    while left < right:
        mid = (left + right) // 2
        if flags[mid]:
            right = mid
        else:
            left = mid + 1
    return left""", "lowest_true([False, False, True])", "2", [("lowest_true([True, True])", "0"), ("lowest_true([False, True, True, True])", "1")],
 "right = mid keeps the candidate, so the loop must stop when both ends meet. <= would never finish.", "Changing < to <= sent the search into a loop that is still running, and has tenure."),
("ok-algorithms-7", "Euclid's Trick", "Swapped arguments", """def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)""", "gcd(8, 12)", "4", [("gcd(12, 8)", "4"), ("gcd(7, 0)", "7"), ("gcd(9, 28)", "1")],
 "If a is smaller, the first call just swaps them round, so the order doesn't matter.", "The arguments were unswapped and the gears now meet once every ice age."),
("ok-algorithms-8", "Majority Report", "Only one candidate kept", """def majority(votes):
    pick, lead = None, 0
    for v in votes:
        if lead == 0:
            pick = v
        lead += 1 if v == pick else -1
    return pick""", "majority(['a', 'b', 'a'])", "'a'", [("majority(['b', 'a', 'a'])", "'a'"), ("majority(['x'])", "'x'")],
 "Votes cancel out in pairs, so a true majority is always the one left standing.", "They replaced it with a recount, then a recount of the recount, then a king."),
("ok-ml-6", "Split Decision", "Test set comes last", """def split(rows, share):
    cut = int(len(rows) * share)
    train = rows[:cut]
    test = rows[cut:]
    return (train, test)""", "split([1, 2, 3, 4], 0.75)", "([1, 2, 3], [4])", [("split([1, 2], 0.5)", "([1], [2])"), ("split([], 0.5)", "([], [])")],
 "Both slices use the same cut, so no row is lost and none is in both sets.", "A + 1 was added to be safe, and one row sat its own exam with the answers."),
("ok-ml-7", "Clip Art", "min() inside max()", """def clip(x, low, high):
    top = min(x, high)
    return max(top, low)""", "clip(12, 0, 10)", "10", [("clip(-3, 0, 10)", "0"), ("clip(5, 0, 10)", "5")],
 "min() enforces the upper limit and max() the lower one. It reads backwards but works.", "min and max were swapped to match their names, and every volume knob went to 11."),
("ok-ml-8", "Zero Division", "Early return of 0.0", """def precision(tp, fp):
    called = tp + fp
    if called == 0:
        return 0.0
    return tp / called""", "precision(0, 0)", "0.0", [("precision(3, 1)", "0.75"), ("precision(0, 5)", "0.0")],
 "With no positive calls there is nothing to divide by, so 0.0 is a sensible answer.", "The guard was removed and the dashboard divided the company by zero."),
("ok-boss-6", "Change Machine", "Greedy with a while inside a for", """def coins(amount):
    used = []
    for c in [10, 5, 2, 1]:
        while amount >= c:
            amount -= c
            used.append(c)
    return used""", "coins(18)", "[10, 5, 2, 1]", [("coins(0)", "[]"), ("coins(4)", "[2, 2]"), ("coins(20)", "[10, 10]")],
 "Taking the largest coin first works for 10, 5, 2 and 1, and >= allows exact matches.", "The machine was rewritten to be fair to small coins and now pays salaries in ones."),
("ok-boss-7", "Run Length", "Flush after the loop", """def squeeze(text):
    out, run = '', 0
    for i, ch in enumerate(text):
        run += 1
        if i + 1 == len(text) or text[i + 1] != ch:
            out += ch + str(run)
            run = 0
    return out""", "squeeze('aab')", "'a2b1'", [("squeeze('')", "''"), ("squeeze('zzz')", "'z3'")],
 "The i + 1 check comes first, so the last run is written out and the index never overflows.", "The check order was flipped and the compressor made files so small they were gone."),
("ok-boss-8", "Moving Average", "Slice past the start?", """def smooth(xs, k):
    out = []
    for i in range(len(xs)):
        window = xs[max(0, i - k + 1): i + 1]
        out.append(sum(window) / len(window))
    return out""", "smooth([2, 4, 6], 2)", "[2.0, 3.0, 5.0]", [("smooth([5], 3)", "[5.0]"), ("smooth([], 2)", "[]")],
 "max(0, ...) keeps early windows short, and dividing by their real length keeps them honest.", "The divisor was fixed to k, and day one of every heatwave was reported as winter."),
]

errors, out = [], []


def run(code, call):
    ns = {}
    exec(code, ns)
    return repr(eval(call, ns))


ALIAS = {"cond": "conditions", "str": "strings", "algo": "algorithms"}
for pid, title, concept, code, fixed, call, expected, shown, why, incident in F:
    lines = code.split("\n")
    good = "\n".join(fixed.get(i + 1, line) for i, line in enumerate(lines))
    got, want = run(code, call), run(good, call)
    if got != shown or want != expected or got == want:
        errors.append(f"{pid}: shown {got} (listed {shown}), fixed {want} (listed {expected})")
    # On a boss, fixing only one of the two bugs must not be enough.
    for n in fixed if len(fixed) > 1 else []:
        half = "\n".join(fixed[n] if i + 1 == n else line for i, line in enumerate(lines))
        if run(half, call) == expected:
            errors.append(f"{pid}: fixing line {n} alone is enough")
    lab = pid.split("-")[1]
    out.append({"level": LABS.index(ALIAS.get(lab, lab)), "id": pid, "title": title, "concept": concept, "lines": lines,
                "bugLines": sorted(fixed), "fixed": {str(k): v for k, v in fixed.items()}, "call": call, "input": call,
                "expected": expected, "actual": got, "explanation": why, "incident": incident})
for pid, title, trap, code, call, expected, checks, why, incident in C:
    for expr, want in [(call, expected)] + checks:
        got = run(code, expr)
        if got != want:
            errors.append(f"{pid}: {expr} gave {got}, expected {want}")
    out.append({"level": LABS.index(pid.split("-")[1]), "id": pid, "title": title, "concept": trap, "lines": code.split("\n"),
                "bugLines": [], "fixed": {}, "call": call, "input": call, "expected": expected, "actual": expected,
                "explanation": why, "incident": incident})
for p in out:
    if max(map(len, p["lines"])) > 60:
        errors.append(f"{p['id']}: a line is too long for a phone")

print(f"Set F: {len(F)} with bugs, {len(C)} bluffs | Errors: {len(errors)}")
for e in errors:
    print("  ERR:", e)
if errors:
    raise SystemExit(1)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "verified_set_f.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, indent=2)

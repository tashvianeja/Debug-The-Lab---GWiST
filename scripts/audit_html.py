# Checks that the game is complete and works offline: files, links, puzzle data and JS syntax.
import json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read()
issues = []

html, css, game, config = read("index.html"), read("css/style.css"), read("js/game.js"), read("js/config.js")

# Every local file the page or stylesheet points to exists, and nothing loads from the internet.
refs = [r for r in re.findall(r'(?:src|href)="([^"#]+)"', html) if not r.startswith("data:")]
refs += [os.path.normpath(os.path.join("css", r)) for r in re.findall(r'url\("([^")]+)"\)', css) if not r.startswith("data:")]
for r in refs:
    if re.match(r"https?:|//", r):
        issues.append(f"External URL: {r}")
    elif not os.path.exists(os.path.join(ROOT, r)):
        issues.append(f"Missing file: {r}")

# Every element the game code looks up is on the page.
ids = set(re.findall(r'id="([^"]+)"', html))
for used in sorted(set(re.findall(r'\$\("([A-Za-z]+)"\)', game))):
    if used not in ids:
        issues.append(f"game.js uses #{used}, which is not in index.html")

# js/puzzles.js matches the verified sources.
data = read("js/puzzles.js")
pool = json.loads(re.search(r"const PUZZLES = (\{.*?\n\});", data, re.S).group(1))
for lab, items in json.loads(re.search(r"const CLEAN = (\{.*?\n\});", data, re.S).group(1)).items():
    if any(p["bugLines"] or p["actual"] != p["expected"] for p in items):
        issues.append(f"{lab}: a bluff round has a bug")
    pool[lab] = pool[lab] + items
built = {p["id"]: p for items in pool.values() for p in items}
retired = {r.split(" | ")[0] for r in read("scripts/retired.txt").splitlines() if r and not r.startswith("#")}
source = {}
for name in ["verified_puzzles", "verified_set_b", "verified_set_c", "verified_set_d", "verified_set_e", "verified_set_f", "verified_clean"]:
    for p in json.loads(read(f"scripts/{name}.json")):
        if p["id"] not in retired:
            source[p["id"]] = p
if sum(map(len, pool.values())) != len(built):
    issues.append("Duplicate puzzle IDs")
if set(built) != set(source):
    issues.append(f"Puzzles differ from the sources: {sorted(set(built) ^ set(source))[:5]}. Run build_puzzles.py")
for lab, items in pool.items():
    for p in items:
        src = source.get(p["id"], {})
        if any(p[k] != src.get(k) for k in ("title", "lines", "bugLines", "input", "expected", "actual", "explanation")):
            issues.append(f"{p['id']} is out of date. Run build_puzzles.py")
        if not p["incident"] or not p["log"]:
            issues.append(f"{p['id']}: no incident report or no console.log values")
        if p["bugLines"] and len(p["bugLines"]) != (2 if lab == "boss" else 1):
            issues.append(f"{p['id']}: wrong number of bug lines")

node = shutil.which("node")
for f in ("js/config.js", "js/puzzles.js", "js/art.js", "js/game.js"):
    if node:
        r = subprocess.run([node, "--check", os.path.join(ROOT, f)], capture_output=True, text=True)
        if r.returncode:
            issues.append(f"JS syntax error in {f}:\n{r.stderr.strip()}")
if not node:
    print("Node.js not found, so the JS syntax check was skipped")

print(f"{len(built)} puzzles, {len(refs)} linked files, {len(ids)} element IDs")
if issues:
    print("AUDIT FAILED:")
    for i in issues:
        print("  -", i)
    sys.exit(1)
print("AUDIT PASSED")

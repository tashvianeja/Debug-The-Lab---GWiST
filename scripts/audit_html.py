# Automated integrity audit for the self-contained index.html game.
import json, re, shutil, subprocess, sys, tempfile, os

path = "index.html"
html = open(path, "r", encoding="utf-8").read()

issues = []

# 1. Control characters (e.g. accidental \b backspace in JS regex)
ctrl = [(i, ord(c)) for i, c in enumerate(html) if ord(c) < 32 and c not in "\n\r\t"]
if ctrl:
    issues.append(f"Found {len(ctrl)} stray control character(s): {ctrl[:5]}")

# 2. Zero external HTTP/HTTPS requests (allow SVG xmlns)
urls = [u for u in re.findall(r'https?://[^\s"\'<>]+', html) if "w3.org/2000/svg" not in u]
if urls:
    issues.append(f"Found external URL(s): {urls}")

# 3. Extract and parse GAME_DATA JSON
m = re.search(r"const GAME_DATA = (\{.*?\n\});", html, re.S)
if not m:
    issues.append("Could not locate GAME_DATA JSON block")
    data = None
else:
    data = json.loads(m.group(1))
    total = sum(len(lvl["puzzles"]) for lvl in data["levels"])
    ids = [p["id"] for lvl in data["levels"] for p in lvl["puzzles"]]
    if len(ids) != len(set(ids)):
        issues.append("Duplicate puzzle IDs found")
    for lvl in data["levels"]:
        for p in lvl["puzzles"]:
            expected_bugs = lvl.get("bugsPerPuzzle", 1)
            if len(p["bugLines"]) != expected_bugs:
                issues.append(f"{p['id']}: expected {expected_bugs} bugLines, got {len(p['bugLines'])}")
            for b in p["bugLines"]:
                if not (1 <= b <= len(p["lines"])):
                    issues.append(f"{p['id']}: bugLine {b} out of range")
    print(f"GAME_DATA OK: {len(data['levels'])} levels, {total} puzzles, {len(data['theme'])} theme tokens")

# 4. Syntax-check every inline <script> block using Node.js (if installed)
scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.S)
print(f"Inline <script> blocks: {len(scripts)}")
node = shutil.which("node")
if node:
    for idx, code in enumerate(scripts, 1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(code)
            tpath = tf.name
        try:
            r = subprocess.run([node, "--check", tpath], capture_output=True, text=True)
            if r.returncode != 0:
                issues.append(f"JS syntax error in script block {idx}:\n{r.stderr.strip()}")
            else:
                print(f"JS syntax OK: script block {idx} ({len(code):,} chars)")
        finally:
            os.remove(tpath)
else:
    print("Node.js not found — skipped JS --check")

# 5. Quick check of Python highlighter regex in output
for line in html.splitlines():
    if "const re =" in line:
        print("Highlighter regex:", line.strip())

# 6. Check embedded logos
for key in ("gwist", "plaksha"):
    if f'{key}: "data:image/png;base64,' not in html:
        issues.append(f"Missing embedded {key} logo data URI")

# 7. Check required elements
for must_have in ("btnPlayAgain", "btnBackGwistEnd", "btnHint", "hudStreak", "hudTimer", "levelProgressTrack"):
    if f'id="{must_have}"' not in html:
        issues.append(f"Missing required element id={must_have}")

print(f"File size: {os.path.getsize(path):,} bytes")
if issues:
    print("AUDIT FAILED:")
    for iss in issues:
        print("  -", iss)
    sys.exit(1)
print("AUDIT PASSED: 0 issues!")

# Generates the single self-contained index.html for "Debug the Lab — GWiST Plaksha"
import base64, io, json, os
from PIL import Image

def logo_to_data_uri(path, max_w, max_h, colors=24):
    im = Image.open(path).convert("RGBA")
    im.thumbnail((max_w, max_h), Image.LANCZOS)
    # Preserve crisp anti-aliased alpha cleanly while keeping file small
    q = im.quantize(colors=colors, method=Image.FASTOCTREE, dither=Image.NONE)
    buf = io.BytesIO()
    q.save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}", len(buf.getvalue())

gwist_uri, gw_bytes = logo_to_data_uri("assets/gwist-wordmark-transparent.png", 300, 100, colors=20)
plaksha_uri, pl_bytes = logo_to_data_uri("assets/plaksha-mark-transparent.png", 88, 88, colors=24)
print(f"Embedded GWiST logo: {gw_bytes} B | Plaksha mark: {pl_bytes} B")

with open("scripts/verified_puzzles.json", "r", encoding="utf-8") as f:
    raw_puzzles = json.load(f)

LEVEL_META = [
    {
        "id": "basics",
        "code": "LAB 01",
        "name": "Basics",
        "subtitle": "Off-by-one, operators, init & swaps",
        "badge": "Warm-Up",
        "timeBonusSeconds": 35,
    },
    {
        "id": "conditions",
        "code": "LAB 02",
        "name": "Conditions",
        "subtitle": "and/or traps, edges & branch order",
        "badge": "Branching",
        "timeBonusSeconds": 40,
    },
    {
        "id": "loops",
        "code": "LAB 03",
        "name": "Loops",
        "subtitle": "Resets, early returns & mutation bugs",
        "badge": "Iteration",
        "timeBonusSeconds": 45,
    },
    {
        "id": "strings",
        "code": "LAB 04",
        "name": "Strings & Data",
        "subtitle": "Slices, immutability, lists & dicts",
        "badge": "Structures",
        "timeBonusSeconds": 45,
    },
    {
        "id": "algorithms",
        "code": "LAB 05",
        "name": "Algorithms",
        "subtitle": "Binary search, sorting, recursion & refs",
        "badge": "Core CS",
        "timeBonusSeconds": 55,
    },
    {
        "id": "ml",
        "code": "LAB 06",
        "name": "Numbers & ML",
        "subtitle": "Denominators, gradients & data leakage",
        "badge": "Applied ML",
        "timeBonusSeconds": 55,
    },
    {
        "id": "boss",
        "code": "LAB 07",
        "name": "Boss Lab",
        "subtitle": "Two interacting bugs per snippet — tap both!",
        "badge": "2-Bug Boss",
        "bugsPerPuzzle": 2,
        "timeBonusSeconds": 75,
    },
]

# Strip verifier-only fields (fixed, call, infiniteGuard, roundOutput)
for idx, lvl in enumerate(LEVEL_META):
    lvl_puzzles = []
    for p in raw_puzzles:
        if p["level"] != idx:
            continue
        item = {
            "id": p["id"],
            "title": p["title"],
            "concept": p["concept"],
            "lines": p["lines"],
            "bugLines": p["bugLines"],
            "input": p["input"],
            "expected": p["expected"],
            "actual": p["actual"],
            "hint": p["hint"],
            "explanation": p["explanation"],
            "fix": p["fix"],
        }
        if "nearMiss" in p:
            item["nearMiss"] = p["nearMiss"]
        lvl_puzzles.append(item)
    lvl["puzzles"] = lvl_puzzles

GAME_DATA = {
    "meta": {
        "title": "Debug the Lab",
        "subtitle": "Spot the sneaky logic bug in working Python code.",
        "edition": "Field Edition · Python",
        "version": "1.0.0",
    },
    # ------------------------------------------------------------------
    # CLUB BRANDING — Update websiteUrl when the GWiST URL is ready!
    # ------------------------------------------------------------------
    "club": {
        "name": "GWiST",
        "fullName": "Girls & Women in STEM",
        "university": "Plaksha University",
        "websiteUrl": "#",
        "websiteLabel": "Back to GWiST",
        "placeholderToast": "GWiST website link isn't added yet — update club.websiteUrl in index.html!",
    },
    # ------------------------------------------------------------------
    # THEME COLORS — Change any hex here to re-skin the entire game.
    # Major colors sampled directly from the attached GWiST & Plaksha logos.
    # ------------------------------------------------------------------
    "theme": {
        "paper": "#F4E9DA",          # Warm parchment (from GWiST logo #F0E0CD)
        "paperCard": "#FFFBF4",      # Crisp ivory index card
        "codeBg": "#F8F1E7",         # Light ledger sheet for code
        "ink": "#044544",            # Deep pine ink (exact GWiST logo ink)
        "muted": "#476462",          # Secondary pine-slate ink
        "lineRule": "#CDBBA5",       # Notebook rule lines
        "brandTeal": "#027978",      # Plaksha canopy teal (exact logo color)
        "brandCyan": "#03A2B5",      # Plaksha lagoon cyan (exact logo color)
        "bugCoral": "#C84B31",       # Warm terracotta for bugs & Boss seal
        "bugCoralSoft": "#FCEAE5",   # Soft coral wash
        "okSage": "#1D7A57",         # Botanical emerald for solved state
        "okSageSoft": "#E3F5ED",     # Soft sage wash
        "hintOchre": "#B5710A",      # Pencil amber for hints & streak
        "hintOchreSoft": "#FEF4DC",  # Sticky-note tint
    },
    "scoring": {
        "basePoints": 100,
        "bossBonus": 60,
        "maxSpeedBonus": 40,
        "streakBonusPerLevel": 10,
        "streakBonusCap": 50,
        "hintStreakCost": 1,
    },
    "messages": {
        "correct": [
            "Clean catch!",
            "Bug squashed!",
            "Sharp eye!",
            "Lab verified!",
            "Nailed it!",
            "Textbook debug!",
        ],
        "firstOfTwo": [
            "Halfway there! One more interacting bug to spot.",
            "Nice catch — now find its partner in crime!",
            "Bug 1 locked in! Keep hunting for the second.",
        ],
        "wrong": [
            "Not that line — trace the values step by step.",
            "That line checks out! Try checking another one.",
            "Good guess! Re-read how Input becomes Actual.",
            "So close — look closely at what changes on each step.",
        ],
        "hintUsed": "Hint unlocked (streak gently stepped back by 1).",
        "allClearHeadline": "All Labs Cleared!",
        "partialClearHeadline": "Lab Report Complete",
        "encouragement": "Every bug you spot trains your engineering instinct. Ready for another pass?",
    },
    "levels": LEVEL_META,
}

# Pretty-print JSON cleanly so a club member can edit content effortlessly
game_data_json = json.dumps(GAME_DATA, indent=2, ensure_ascii=False)

HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="theme-color" content="#F4E9DA" />
<title>Debug the Lab — GWiST Plaksha</title>

<!--
  =====================================================================
  DEBUG THE LAB — GWiST × Plaksha University
  Single self-contained HTML file (no external libraries, zero CDN calls).

  HOW TO CUSTOMIZE:
  1. Edit `GAME_DATA` right below (colors, club URL, messages, levels, puzzles).
  2. To wire the GWiST website link, replace `websiteUrl: "#"` with your URL.
  3. After editing puzzles, run `python scripts/verify_puzzles.py` (optional).
  =====================================================================
-->

<script>
const GAME_DATA = {game_data_json};

// Inline brand marks extracted directly from the attached GWiST & Plaksha logos.
const BRAND_LOGOS = {{
  gwist: "{gwist_uri}",
  plaksha: "{plaksha_uri}",
}};
</script>

<style>
  /* -------------------------------------------------------------------
     DESIGN TOKENS (automatically synced from GAME_DATA.theme on boot)
     ------------------------------------------------------------------- */
  :root {{
    --paper: #F4E9DA;
    --paper-card: #FFFBF4;
    --code-bg: #F8F1E7;
    --ink: #044544;
    --muted: #476462;
    --line-rule: #CDBBA5;
    --brand-teal: #027978;
    --brand-cyan: #03A2B5;
    --bug-coral: #C84B31;
    --bug-coral-soft: #FCEAE5;
    --ok-sage: #1D7A57;
    --ok-sage-soft: #E3F5ED;
    --hint-ochre: #B5710A;
    --hint-ochre-soft: #FEF4DC;

    /* Typography stacks — zero external font downloads */
    --font-display: "Iowan Old Style", "Palatino Linotype", "Book Antiqua", Palatino, Georgia, serif;
    --font-sans: "Avenir Next", "Segoe UI", "Helvetica Neue", system-ui, -apple-system, sans-serif;
    --font-mono: "Cascadia Code", "JetBrains Mono", "SFMono-Regular", Menlo, Consolas, "Liberation Mono", monospace;

    --border: 1.5px solid var(--ink);
    --shadow-sm: 2px 2px 0 var(--ink);
    --shadow-md: 4px 4px 0 var(--ink);
    --radius: 10px;
    --radius-sm: 7px;

    /* Subtle topographic contour motif inspired by the GWiST logo */
    --topo-bg: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420' viewBox='0 0 420 420'%3E%3Cg fill='none' stroke='%23C9B295' stroke-width='1.1' stroke-opacity='0.38'%3E%3Cpath d='M-20 70 C60 20, 140 120, 230 68 C310 22, 370 95, 440 55'/%3E%3Cpath d='M-20 112 C75 62, 148 164, 240 110 C320 62, 378 135, 440 96'/%3E%3Cpath d='M-20 156 C86 108, 156 205, 250 152 C330 105, 386 175, 440 138'/%3E%3Cpath d='M-20 245 C65 290, 150 200, 245 252 C328 298, 372 228, 440 268'/%3E%3Cpath d='M-20 288 C75 332, 160 242, 255 295 C335 340, 380 272, 440 310'/%3E%3Cpath d='M-20 332 C85 372, 170 286, 265 338 C342 380, 388 316, 440 352'/%3E%3Cellipse cx='95' cy='198' rx='58' ry='22' transform='rotate(-8 95 198)'/%3E%3Cellipse cx='95' cy='198' rx='32' ry='10' transform='rotate(-8 95 198)'/%3E%3Cellipse cx='338' cy='194' rx='46' ry='18' transform='rotate(10 338 194)'/%3E%3C/g%3E%3C/svg%3E");
  }}

  *, *::before, *::after {{ box-sizing: border-box; }}

  html, body {{
    margin: 0;
    padding: 0;
    min-height: 100%;
    background-color: var(--paper);
    background-image: var(--topo-bg);
    background-size: 420px 420px;
    color: var(--ink);
    font-family: var(--font-sans);
    -webkit-font-smoothing: antialiased;
    -webkit-tap-highlight-color: transparent;
  }}

  body {{
    display: flex;
    flex-direction: column;
    min-height: 100dvh;
    padding: env(safe-area-inset-top) 0 env(safe-area-inset-bottom);
  }}

  /* Keep focus crisp for keyboard accessibility */
  :focus-visible {{
    outline: 2.5px solid var(--brand-cyan);
    outline-offset: 2px;
  }}

  .app-shell {{
    width: 100%;
    max-width: 720px;
    margin: 0 auto;
    padding: 14px 14px 28px;
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}

  /* ---------------- Top Utility Header ---------------- */
  .topbar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding-bottom: 10px;
    border-bottom: 1.5px solid var(--ink);
  }}

  .brand-lockup {{
    display: flex;
    align-items: center;
    gap: 10px;
    background: none;
    border: none;
    padding: 0;
    cursor: pointer;
    color: inherit;
    text-align: left;
  }}

  .brand-lockup img.logo-gwist {{
    height: 22px;
    width: auto;
    display: block;
  }}

  .brand-sep {{
    width: 1px;
    height: 18px;
    background: var(--line-rule);
  }}

  .brand-lockup img.logo-plaksha {{
    height: 22px;
    width: auto;
    display: block;
  }}

  .topbar-actions {{
    display: flex;
    align-items: center;
    gap: 6px;
  }}

  .icon-btn {{
    appearance: none;
    border: var(--border);
    background: var(--paper-card);
    color: var(--ink);
    border-radius: var(--radius-sm);
    height: 36px;
    min-width: 36px;
    padding: 0 10px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 5px;
    font-family: var(--font-sans);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    cursor: pointer;
    box-shadow: var(--shadow-sm);
    transition: transform 0.09s ease, box-shadow 0.09s ease, background-color 0.12s ease;
  }}

  .icon-btn:active {{
    transform: translate(2px, 2px);
    box-shadow: 0 0 0 var(--ink);
  }}

  .icon-btn[aria-pressed="true"] {{
    background: var(--code-bg);
    color: var(--muted);
  }}

  /* ---------------- Editorial Card Shell ---------------- */
  .sheet {{
    background: var(--paper-card);
    border: var(--border);
    border-radius: var(--radius);
    box-shadow: var(--shadow-md);
    position: relative;
    overflow: hidden;
  }}

  .screen {{
    display: none;
    animation: sheetIn 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  }}

  .screen.active {{
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}

  @keyframes sheetIn {{
    from {{ opacity: 0; transform: translateY(8px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}

  /* ---------------- Buttons ---------------- */
  .btn {{
    appearance: none;
    border: var(--border);
    border-radius: var(--radius-sm);
    padding: 13px 20px;
    font-family: var(--font-sans);
    font-size: 0.96rem;
    font-weight: 700;
    letter-spacing: 0.01em;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    text-decoration: none;
    box-shadow: var(--shadow-sm);
    transition: transform 0.09s ease, box-shadow 0.09s ease, background-color 0.15s ease;
    min-height: 48px;
  }}

  .btn:active:not(:disabled) {{
    transform: translate(2px, 2px);
    box-shadow: 0 0 0 var(--ink);
  }}

  .btn:disabled {{
    opacity: 0.48;
    cursor: not-allowed;
    box-shadow: none;
  }}

  .btn-primary {{
    background: var(--brand-teal);
    color: #FFFDF8;
  }}

  .btn-primary:hover:not(:disabled) {{
    background: var(--ink);
  }}

  .btn-secondary {{
    background: var(--paper-card);
    color: var(--ink);
  }}

  .btn-secondary:hover:not(:disabled) {{
    background: var(--code-bg);
  }}

  .btn-hint {{
    background: var(--hint-ochre-soft);
    color: var(--ink);
    border-color: var(--ink);
  }}

  .btn-hint:hover:not(:disabled) {{
    background: #FDEBC0;
  }}

  /* ---------------- Rubber Stamp Badge ---------------- */
  .stamp {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-family: var(--font-mono);
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 4px 9px;
    border-radius: 4px;
    border: 1.5px solid currentColor;
    line-height: 1.1;
    white-space: nowrap;
  }}

  .stamp-teal {{ color: var(--brand-teal); background: #E6F4F3; }}
  .stamp-coral {{ color: var(--bug-coral); background: var(--bug-coral-soft); transform: rotate(-1.5deg); }}
  .stamp-sage {{ color: var(--ok-sage); background: var(--ok-sage-soft); transform: rotate(1.5deg); }}
  .stamp-ochre {{ color: var(--hint-ochre); background: var(--hint-ochre-soft); }}

  /* ---------------- Start / Cover Screen ---------------- */
  .cover-sheet {{
    padding: 24px 20px 22px;
  }}

  .cover-ribbon {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 18px;
    padding-bottom: 12px;
    border-bottom: 1px dashed var(--line-rule);
  }}

  .cover-kicker {{
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--brand-teal);
  }}

  .cover-title {{
    font-family: var(--font-display);
    font-size: clamp(2.15rem, 8.2vw, 3.25rem);
    font-weight: 700;
    line-height: 1.02;
    letter-spacing: -0.02em;
    margin: 0 0 10px;
    color: var(--ink);
  }}

  .cover-title span.accent-mark {{
    color: var(--brand-teal);
    font-style: italic;
  }}

  .cover-sub {{
    font-size: 1rem;
    line-height: 1.5;
    color: var(--muted);
    margin: 0 0 20px;
    max-width: 50ch;
  }}

  /* Mini interactive teaser snippet on cover */
  .teaser-slip {{
    background: var(--code-bg);
    border: 1.5px solid var(--ink);
    border-radius: var(--radius-sm);
    padding: 12px 14px;
    margin-bottom: 18px;
    font-family: var(--font-mono);
    font-size: 0.8rem;
    line-height: 1.65;
    position: relative;
  }}

  .teaser-line {{
    display: flex;
    gap: 10px;
    padding: 2px 6px;
    border-radius: 4px;
    white-space: pre;
    overflow: hidden;
    text-overflow: ellipsis;
  }}

  .teaser-line .ln {{
    color: var(--muted);
    opacity: 0.7;
    width: 12px;
    flex-shrink: 0;
  }}

  .teaser-line.highlight {{
    background: var(--bug-coral-soft);
    outline: 1.5px dashed var(--bug-coral);
  }}

  .teaser-tag {{
    position: absolute;
    right: 10px;
    top: -11px;
    transform: rotate(2deg);
  }}

  .cover-facts {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-bottom: 20px;
  }}

  .fact-pill {{
    border: 1px solid var(--line-rule);
    background: var(--paper);
    border-radius: var(--radius-sm);
    padding: 9px 10px;
    text-align: center;
  }}

  .fact-num {{
    display: block;
    font-family: var(--font-display);
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--ink);
    line-height: 1.1;
  }}

  .fact-lbl {{
    display: block;
    font-family: var(--font-mono);
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
    margin-top: 2px;
  }}

  .cover-cta-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
  }}

  .cover-cta-row .btn-primary {{
    flex: 1 1 200px;
  }}

  .cover-cta-row .btn-secondary {{
    flex: 0 1 auto;
  }}

  /* Level Curriculum Grid */
  .levels-preview {{
    padding: 16px 18px;
  }}

  .section-head {{
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 12px;
  }}

  .section-head h2 {{
    font-family: var(--font-display);
    font-size: 1.15rem;
    margin: 0;
  }}

  .section-head span {{
    font-family: var(--font-mono);
    font-size: 0.7rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.06em;
  }}

  .level-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 8px;
  }}

  .level-tile {{
    appearance: none;
    text-align: left;
    border: 1.5px solid var(--ink);
    background: var(--paper);
    border-radius: var(--radius-sm);
    padding: 10px 11px;
    cursor: pointer;
    color: var(--ink);
    display: flex;
    flex-direction: column;
    gap: 4px;
    transition: transform 0.1s ease, background-color 0.12s ease, box-shadow 0.1s ease;
  }}

  .level-tile:hover {{
    background: #FFFDF8;
    box-shadow: var(--shadow-sm);
    transform: translate(-1px, -1px);
  }}

  .level-tile:active {{
    transform: translate(1px, 1px);
    box-shadow: none;
  }}

  .level-tile.boss {{
    background: var(--bug-coral-soft);
    border-color: var(--bug-coral);
  }}

  .level-tile.done {{
    background: var(--ok-sage-soft);
  }}

  .lt-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 700;
    color: var(--muted);
    letter-spacing: 0.06em;
  }}

  .level-tile.boss .lt-top {{ color: var(--bug-coral); }}
  .level-tile.done .lt-top {{ color: var(--ok-sage); }}

  .lt-name {{
    font-family: var(--font-display);
    font-size: 1.02rem;
    font-weight: 700;
    line-height: 1.15;
  }}

  .lt-meta {{
    font-size: 0.72rem;
    color: var(--muted);
    line-height: 1.3;
  }}

  /* ---------------- HUD / Progress Strip ---------------- */
  .hud {{
    display: flex;
    flex-direction: column;
    gap: 9px;
  }}

  .hud-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
  }}

  .hud-stats {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }}

  .stat-chip {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: var(--paper-card);
    border: 1.5px solid var(--ink);
    border-radius: 999px;
    padding: 4px 10px;
    font-family: var(--font-mono);
    font-size: 0.75rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
  }}

  .stat-chip.streak-hot {{
    background: var(--hint-ochre-soft);
    border-color: var(--hint-ochre);
    color: var(--ink);
  }}

  .stat-chip.score-chip {{
    background: #E6F4F3;
    border-color: var(--brand-teal);
  }}

  .progress-track {{
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 5px;
  }}

  .level-seg {{
    height: 9px;
    border-radius: 999px;
    border: 1px solid var(--ink);
    background: var(--paper-card);
    overflow: hidden;
    position: relative;
    cursor: pointer;
    padding: 0;
  }}

  .level-seg-fill {{
    height: 100%;
    background: var(--brand-teal);
    transition: width 0.3s ease;
  }}

  .level-seg.current {{
    box-shadow: 0 0 0 2px var(--brand-cyan);
  }}

  .level-seg.boss .level-seg-fill {{
    background: var(--bug-coral);
  }}

  /* Friendly pace bar (speed bonus only, never punishes) */
  .pace-wrap {{
    display: flex;
    align-items: center;
    gap: 8px;
    font-family: var(--font-mono);
    font-size: 0.69rem;
    color: var(--muted);
  }}

  .pace-bar {{
    flex: 1;
    height: 5px;
    background: var(--line-rule);
    border-radius: 999px;
    overflow: hidden;
    opacity: 0.85;
  }}

  .pace-fill {{
    height: 100%;
    background: var(--brand-cyan);
    width: 100%;
    transition: width 0.25s linear, background-color 0.3s ease;
  }}

  /* ---------------- Puzzle Sheet ---------------- */
  .puzzle-head {{
    padding: 15px 16px 12px;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 10px;
    border-bottom: 1.5px solid var(--ink);
    background: #FFFDF8;
  }}

  .puzzle-meta-line {{
    font-family: var(--font-mono);
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--brand-teal);
    margin-bottom: 3px;
  }}

  .puzzle-meta-line.boss-text {{
    color: var(--bug-coral);
  }}

  .puzzle-title {{
    font-family: var(--font-display);
    font-size: 1.42rem;
    font-weight: 700;
    margin: 0;
    line-height: 1.15;
  }}

  .puzzle-badges {{
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 6px;
    flex-shrink: 0;
  }}

  /* Boss 2-bug counter pips */
  .boss-pips {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-family: var(--font-mono);
    font-size: 0.68rem;
    font-weight: 700;
    color: var(--bug-coral);
  }}

  .boss-pip {{
    width: 11px;
    height: 11px;
    border-radius: 3px;
    border: 1.5px solid var(--bug-coral);
    background: transparent;
    transition: background-color 0.2s ease, transform 0.2s ease;
  }}

  .boss-pip.found {{
    background: var(--ok-sage);
    border-color: var(--ok-sage);
    transform: scale(1.1);
  }}

  /* I/O Test Slip */
  .io-slip {{
    display: grid;
    grid-template-columns: 1fr;
    border-bottom: 1.5px dashed var(--line-rule);
    background: var(--paper);
  }}

  @media (min-width: 560px) {{
    .io-slip {{
      grid-template-columns: 1.35fr 1fr 1fr;
    }}
  }}

  .io-cell {{
    padding: 9px 14px;
    border-bottom: 1px dashed var(--line-rule);
  }}

  .io-cell:last-child {{ border-bottom: none; }}

  @media (min-width: 560px) {{
    .io-cell {{
      border-bottom: none;
      border-right: 1px dashed var(--line-rule);
    }}
    .io-cell:last-child {{ border-right: none; }}
  }}

  .io-label {{
    display: flex;
    align-items: center;
    gap: 5px;
    font-family: var(--font-mono);
    font-size: 0.64rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
    margin-bottom: 3px;
  }}

  .io-dot {{
    width: 7px;
    height: 7px;
    border-radius: 50%;
    display: inline-block;
  }}

  .io-val {{
    font-family: var(--font-mono);
    font-size: 0.84rem;
    font-weight: 600;
    color: var(--ink);
    word-break: break-word;
  }}

  .io-val.expected {{ color: var(--ok-sage); }}
  .io-val.actual {{ color: var(--bug-coral); }}

  /* Prompt instruction bar */
  .prompt-strip {{
    padding: 8px 14px;
    background: #FFFBF4;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    border-bottom: 1px solid var(--line-rule);
    font-size: 0.8rem;
    color: var(--muted);
  }}

  .prompt-strip strong {{ color: var(--ink); }}

  .kbd-hint {{
    display: none;
    font-family: var(--font-mono);
    font-size: 0.66rem;
    color: var(--muted);
    border: 1px solid var(--line-rule);
    border-radius: 4px;
    padding: 2px 6px;
  }}

  @media (hover: hover) and (pointer: fine) {{
    .kbd-hint {{ display: inline-block; }}
  }}

  /* Interactive Code Lines */
  .code-well {{
    background: var(--code-bg);
    padding: 8px 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }}

  .code-line {{
    width: 100%;
    min-height: 48px;
    appearance: none;
    border: none;
    background: transparent;
    display: flex;
    align-items: center;
    gap: 0;
    padding: 8px 14px 8px 0;
    text-align: left;
    cursor: pointer;
    position: relative;
    transition: background-color 0.14s ease;
    border-left: 4px solid transparent;
  }}

  .code-line:hover:not(:disabled) {{
    background: rgba(2, 121, 120, 0.08);
    border-left-color: var(--brand-teal);
  }}

  .code-line:active:not(:disabled) {{
    background: rgba(2, 121, 120, 0.15);
  }}

  .code-line:disabled {{
    cursor: default;
  }}

  .code-line .ln {{
    width: 38px;
    flex-shrink: 0;
    text-align: right;
    padding-right: 12px;
    font-family: var(--font-mono);
    font-size: 0.75rem;
    color: var(--muted);
    user-select: none;
    font-variant-numeric: tabular-nums;
  }}

  .code-line .src {{
    font-family: var(--font-mono);
    font-size: 0.87rem;
    line-height: 1.45;
    white-space: pre;
    color: var(--ink);
    padding-right: 44px;
  }}

  .code-line .status-tag {{
    position: sticky;
    right: 8px;
    margin-left: auto;
    font-family: var(--font-mono);
    font-size: 0.66rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 2px 7px;
    border-radius: 4px;
    display: none;
    flex-shrink: 0;
  }}

  .code-line.wrong {{
    background: var(--bug-coral-soft);
    border-left-color: var(--bug-coral);
    animation: nudgeShake 0.34s ease;
  }}

  .code-line.wrong .status-tag {{
    display: inline-block;
    color: var(--bug-coral);
    background: #FFFBF4;
    border: 1px solid var(--bug-coral);
  }}

  .code-line.found {{
    background: var(--ok-sage-soft);
    border-left-color: var(--ok-sage);
  }}

  .code-line.found .status-tag {{
    display: inline-block;
    color: #FFFDF8;
    background: var(--ok-sage);
  }}

  .code-line.found-partial {{
    background: var(--hint-ochre-soft);
    border-left-color: var(--hint-ochre);
  }}

  .code-line.found-partial .status-tag {{
    display: inline-block;
    color: #FFFDF8;
    background: var(--hint-ochre);
  }}

  @keyframes nudgeShake {{
    0%, 100% {{ transform: translateX(0); }}
    22% {{ transform: translateX(-5px); }}
    48% {{ transform: translateX(5px); }}
    74% {{ transform: translateX(-3px); }}
  }}

  /* Lightweight Python Syntax Highlighting */
  .tok-kw {{ color: var(--brand-teal); font-weight: 700; }}
  .tok-fn {{ color: var(--ink); font-weight: 700; }}
  .tok-str {{ color: #9C4327; }}
  .tok-num {{ color: #02667D; font-weight: 600; }}
  .tok-com {{ color: #6B807D; font-style: italic; }}
  .tok-bi {{ color: #0B5C72; }}

  /* Feedback / Hint / Explanation Area */
  .puzzle-footer {{
    padding: 12px 14px 14px;
    border-top: 1.5px solid var(--ink);
    background: #FFFDF8;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}

  .note-box {{
    border-radius: var(--radius-sm);
    padding: 11px 13px;
    font-size: 0.89rem;
    line-height: 1.48;
    border: 1.5px solid var(--ink);
    display: none;
  }}

  .note-box.show {{
    display: block;
    animation: sheetIn 0.2s ease;
  }}

  .note-box.hint {{
    background: var(--hint-ochre-soft);
    border-color: var(--hint-ochre);
  }}

  .note-box.nudge {{
    background: var(--bug-coral-soft);
    border-color: var(--bug-coral);
  }}

  .note-box.partial {{
    background: var(--hint-ochre-soft);
    border-color: var(--hint-ochre);
  }}

  .note-box.solved {{
    background: var(--ok-sage-soft);
    border-color: var(--ok-sage);
  }}

  .note-title {{
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    margin-bottom: 4px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }}

  .note-box.solved .note-title {{ color: var(--ok-sage); }}
  .note-box.nudge .note-title {{ color: var(--bug-coral); }}
  .note-box.hint .note-title,
  .note-box.partial .note-title {{ color: var(--hint-ochre); }}

  .fix-preview {{
    margin-top: 8px;
    background: #FFFBF4;
    border: 1px dashed var(--ok-sage);
    border-radius: 5px;
    padding: 7px 10px;
    font-family: var(--font-mono);
    font-size: 0.79rem;
    color: var(--ink);
    white-space: pre-wrap;
    overflow-x: auto;
  }}

  .fix-preview-lbl {{
    font-size: 0.62rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--ok-sage);
    font-weight: 700;
    display: block;
    margin-bottom: 2px;
  }}

  .controls-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
  }}

  .controls-row .btn {{
    min-height: 44px;
    padding: 10px 16px;
    font-size: 0.9rem;
  }}

  .controls-row .btn-primary {{
    margin-left: auto;
    min-width: 148px;
  }}

  /* ---------------- Level Clear / End Report Screens ---------------- */
  .milestone-sheet {{
    padding: 26px 22px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 14px;
  }}

  .milestone-title {{
    font-family: var(--font-display);
    font-size: clamp(1.8rem, 6vw, 2.4rem);
    margin: 0;
    line-height: 1.08;
  }}

  .milestone-sub {{
    color: var(--muted);
    font-size: 0.96rem;
    line-height: 1.5;
    max-width: 44ch;
    margin: 0;
  }}

  .stats-grid {{
    width: 100%;
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 9px;
    margin: 4px 0;
  }}

  @media (min-width: 520px) {{
    .stats-grid {{
      grid-template-columns: repeat(4, 1fr);
    }}
  }}

  .stat-card {{
    background: var(--paper);
    border: 1.5px solid var(--ink);
    border-radius: var(--radius-sm);
    padding: 12px 10px;
  }}

  .stat-card .big {{
    display: block;
    font-family: var(--font-display);
    font-size: 1.65rem;
    font-weight: 700;
    color: var(--ink);
    line-height: 1.1;
  }}

  .stat-card .lbl {{
    font-family: var(--font-mono);
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--muted);
    margin-top: 3px;
    display: block;
  }}

  .report-levels {{
    width: 100%;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
    gap: 7px;
    text-align: left;
  }}

  .report-pill {{
    border: 1px solid var(--line-rule);
    background: var(--code-bg);
    border-radius: 6px;
    padding: 7px 9px;
    font-family: var(--font-mono);
    font-size: 0.7rem;
    display: flex;
    flex-direction: column;
    gap: 2px;
  }}

  .report-pill.cleared {{
    border-color: var(--ok-sage);
    background: var(--ok-sage-soft);
  }}

  .end-actions {{
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    justify-content: center;
    margin-top: 6px;
  }}

  .end-actions .btn {{
    flex: 1 1 180px;
  }}

  /* ---------------- Level Drawer Modal ---------------- */
  .modal-backdrop {{
    position: fixed;
    inset: 0;
    background: rgba(4, 69, 68, 0.45);
    display: none;
    align-items: flex-end;
    justify-content: center;
    padding: 12px;
    z-index: 40;
  }}

  .modal-backdrop.open {{
    display: flex;
  }}

  @media (min-width: 560px) {{
    .modal-backdrop {{
      align-items: center;
    }}
  }}

  .modal-card {{
    width: 100%;
    max-width: 580px;
    max-height: 82dvh;
    overflow-y: auto;
    padding: 18px;
  }}

  /* ---------------- Floating Score Pop ---------------- */
  .score-pop {{
    position: fixed;
    top: 72px;
    left: 50%;
    transform: translateX(-50%);
    background: var(--ink);
    color: #FFFBF4;
    font-family: var(--font-mono);
    font-size: 0.8rem;
    font-weight: 700;
    padding: 7px 14px;
    border-radius: 999px;
    box-shadow: var(--shadow-sm);
    z-index: 60;
    pointer-events: none;
    opacity: 0;
    animation: popUp 1.35s ease forwards;
  }}

  @keyframes popUp {{
    0% {{ opacity: 0; transform: translate(-50%, 10px) scale(0.92); }}
    15% {{ opacity: 1; transform: translate(-50%, 0) scale(1); }}
    78% {{ opacity: 1; transform: translate(-50%, -8px) scale(1); }}
    100% {{ opacity: 0; transform: translate(-50%, -22px) scale(0.95); }}
  }}

  /* ---------------- Toast for Placeholder GWiST Link ---------------- */
  .toast {{
    position: fixed;
    bottom: 20px;
    left: 50%;
    transform: translateX(-50%) translateY(16px);
    background: var(--ink);
    color: #FFFBF4;
    padding: 10px 16px;
    border-radius: var(--radius-sm);
    font-size: 0.84rem;
    line-height: 1.35;
    max-width: calc(100vw - 28px);
    text-align: center;
    box-shadow: var(--shadow-md);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s ease, transform 0.2s ease;
    z-index: 70;
  }}

  .toast.show {{
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }}

  /* ---------------- Footer ---------------- */
  .app-footer {{
    margin-top: auto;
    padding-top: 12px;
    border-top: 1px dashed var(--line-rule);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    font-size: 0.78rem;
    color: var(--muted);
  }}

  .footer-link {{
    color: var(--brand-teal);
    font-weight: 700;
    text-decoration: underline;
    text-underline-offset: 3px;
    background: none;
    border: none;
    padding: 0;
    font-family: inherit;
    font-size: inherit;
    cursor: pointer;
  }}

  @media (prefers-reduced-motion: reduce) {{
    *, *::before, *::after {{
      animation-duration: 0.01ms !important;
      transition-duration: 0.01ms !important;
    }}
  }}
</style>
</head>
<body>

<div class="app-shell">

  <!-- TOP BAR -->
  <header class="topbar">
    <button type="button" class="brand-lockup" id="btnHome" aria-label="Return to Debug the Lab home">
      <img class="logo-gwist" id="hdrLogoGwist" alt="GWiST" />
      <span class="brand-sep" aria-hidden="true"></span>
      <img class="logo-plaksha" id="hdrLogoPlaksha" alt="Plaksha University" />
    </button>

    <div class="topbar-actions">
      <button type="button" class="icon-btn" id="btnLevels" aria-label="Open lab levels map">
        Labs
      </button>
      <button type="button" class="icon-btn" id="btnSound" aria-label="Toggle sound effects" aria-pressed="false">
        Sound
      </button>
    </div>
  </header>

  <!-- SCREEN 1: START / COVER -->
  <main class="screen active" id="screenStart">
    <section class="sheet cover-sheet">
      <div class="cover-ribbon">
        <span class="cover-kicker" id="coverEdition">Field Edition · Python</span>
        <span class="stamp stamp-teal" id="coverBestStamp" hidden>Best 0</span>
      </div>

      <h1 class="cover-title">Debug the <span class="accent-mark">Lab</span></h1>
      <p class="cover-sub" id="coverSubtitle">
        Every snippet runs cleanly — it just gives the wrong answer. Spot the sneaky logic bug and tap that line.
      </p>

      <!-- Tiny visual teaser showing the tactile lab-notebook style -->
      <div class="teaser-slip" aria-hidden="true">
        <span class="stamp stamp-coral teaser-tag">Tap the bug</span>
        <div class="teaser-line"><span class="ln">1</span><span><span class="tok-kw">def</span> <span class="tok-fn">sum_to_n</span>(n):</span></div>
        <div class="teaser-line"><span class="ln">2</span><span>    total = <span class="tok-num">0</span></span></div>
        <div class="teaser-line highlight"><span class="ln">3</span><span>    <span class="tok-kw">for</span> i <span class="tok-kw">in</span> <span class="tok-bi">range</span>(<span class="tok-num">1</span>, n):  <span class="tok-com"># stops early!</span></span></div>
        <div class="teaser-line"><span class="ln">4</span><span>        total += i</span></div>
      </div>

      <div class="cover-facts">
        <div class="fact-pill">
          <span class="fact-num" id="statLevelCount">7</span>
          <span class="fact-lbl">Labs</span>
        </div>
        <div class="fact-pill">
          <span class="fact-num" id="statPuzzleCount">42</span>
          <span class="fact-lbl">Puzzles</span>
        </div>
        <div class="fact-pill">
          <span class="fact-num">0</span>
          <span class="fact-lbl">Syntax Errors</span>
        </div>
      </div>

      <div class="cover-cta-row">
        <button type="button" class="btn btn-primary" id="btnStart">Start Lab →</button>
        <button type="button" class="btn btn-secondary" id="btnResume" hidden>Resume Progress</button>
      </div>
    </section>

    <section class="sheet levels-preview">
      <div class="section-head">
        <h2>Lab Track</h2>
        <span>Jump to any level</span>
      </div>
      <div class="level-grid" id="coverLevelGrid"></div>
    </section>
  </main>

  <!-- SCREEN 2: ACTIVE PUZZLE -->
  <main class="screen" id="screenGame">
    <div class="hud">
      <div class="hud-row">
        <div class="hud-stats">
          <span class="stat-chip score-chip" id="hudScore">0 pts</span>
          <span class="stat-chip" id="hudStreak">Streak 0</span>
          <span class="stat-chip" id="hudTimer">0:00</span>
        </div>
        <span class="stamp stamp-teal" id="hudProgressText">1 / 42</span>
      </div>

      <div class="progress-track" id="levelProgressTrack" aria-label="Level progress"></div>

      <div class="pace-wrap">
        <span id="paceLabel">Speed bonus</span>
        <div class="pace-bar" aria-hidden="true">
          <div class="pace-fill" id="paceFill"></div>
        </div>
        <span id="paceBonusVal">+40</span>
      </div>
    </div>

    <article class="sheet">
      <header class="puzzle-head">
        <div>
          <div class="puzzle-meta-line" id="puzzleLevelMeta">LAB 01 · BASICS · 1 OF 6</div>
          <h2 class="puzzle-title" id="puzzleTitle">Puzzle Title</h2>
        </div>
        <div class="puzzle-badges">
          <span class="stamp stamp-teal" id="puzzleConceptStamp">Off-by-one</span>
          <div class="boss-pips" id="bossPips" hidden>
            <span id="bossPipsText">0/2 bugs</span>
            <span class="boss-pip" id="pip1"></span>
            <span class="boss-pip" id="pip2"></span>
          </div>
        </div>
      </header>

      <div class="io-slip">
        <div class="io-cell">
          <span class="io-label"><span class="io-dot" style="background: var(--brand-cyan)"></span>Input</span>
          <div class="io-val" id="ioInput">-</div>
        </div>
        <div class="io-cell">
          <span class="io-label"><span class="io-dot" style="background: var(--ok-sage)"></span>Expected</span>
          <div class="io-val expected" id="ioExpected">-</div>
        </div>
        <div class="io-cell">
          <span class="io-label"><span class="io-dot" style="background: var(--bug-coral)"></span>Actual</span>
          <div class="io-val actual" id="ioActual">-</div>
        </div>
      </div>

      <div class="prompt-strip">
        <span id="promptInstruction">Tap the <strong>1 line</strong> with the logic bug.</span>
        <span class="kbd-hint">Keys: 1-9 · H hint</span>
      </div>

      <div class="code-well" id="codeWell" role="group" aria-label="Code snippet lines"></div>

      <div class="puzzle-footer">
        <div class="note-box hint" id="hintBox" role="status">
          <div class="note-title"><span>Hint</span></div>
          <div id="hintText"></div>
        </div>

        <div class="note-box nudge" id="nudgeBox" role="status">
          <div class="note-title"><span>Keep looking</span></div>
          <div id="nudgeText"></div>
        </div>

        <div class="note-box partial" id="partialBox" role="status">
          <div class="note-title"><span>Bug 1 of 2 found!</span></div>
          <div id="partialText"></div>
        </div>

        <div class="note-box solved" id="solvedBox" role="status">
          <div class="note-title">
            <span id="solvedHeadline">Bug squashed!</span>
            <span id="solvedPointsBadge">+100 pts</span>
          </div>
          <div style="margin-bottom:6px;">
            <span class="stamp stamp-sage" id="solvedConceptStamp" style="transform:none;font-size:0.64rem;padding:2px 7px;"></span>
          </div>
          <div id="solvedText"></div>
          <div class="fix-preview" id="fixPreviewWrap">
            <span class="fix-preview-lbl">Clean fix</span>
            <span id="fixPreviewCode"></span>
          </div>
        </div>

        <div class="controls-row">
          <button type="button" class="btn btn-hint" id="btnHint">
            Hint <span style="opacity:.75;font-weight:600;font-size:.78rem" id="hintCostTag">(-1 streak)</span>
          </button>
          <button type="button" class="btn btn-primary" id="btnNext" hidden>Next Puzzle →</button>
        </div>
      </div>
    </article>
  </main>

  <!-- SCREEN 3: LEVEL CLEARED MILESTONE -->
  <main class="screen" id="screenLevelClear">
    <section class="sheet milestone-sheet">
      <span class="stamp stamp-sage" id="mcStamp">LAB 01 CLEARED</span>
      <h2 class="milestone-title" id="mcTitle">Basics Complete!</h2>
      <p class="milestone-sub" id="mcSub">Nice debugging. Ready to step up the difficulty?</p>

      <div class="stats-grid">
        <div class="stat-card">
          <span class="big" id="mcScore">0</span>
          <span class="lbl">Total Score</span>
        </div>
        <div class="stat-card">
          <span class="big" id="mcAccuracy">100%</span>
          <span class="lbl">First-Tap</span>
        </div>
        <div class="stat-card">
          <span class="big" id="mcStreak">0</span>
          <span class="lbl">Best Streak</span>
        </div>
        <div class="stat-card">
          <span class="big" id="mcTime">0:00</span>
          <span class="lbl">Lab Time</span>
        </div>
      </div>

      <div class="end-actions">
        <button type="button" class="btn btn-primary" id="btnNextLevel">Next Lab →</button>
        <button type="button" class="btn btn-secondary" id="btnFinishEarly">View Lab Report</button>
      </div>
    </section>
  </main>

  <!-- SCREEN 4: FINAL REPORT / END SCREEN -->
  <main class="screen" id="screenEnd">
    <section class="sheet milestone-sheet">
      <span class="stamp stamp-teal" id="endStamp">Lab Report</span>
      <h2 class="milestone-title" id="endTitle">All Labs Cleared!</h2>
      <p class="milestone-sub" id="endSub"></p>

      <div class="stats-grid">
        <div class="stat-card">
          <span class="big" id="endScore">0</span>
          <span class="lbl">Final Score</span>
        </div>
        <div class="stat-card">
          <span class="big" id="endSolved">0/42</span>
          <span class="lbl">Bugs Found</span>
        </div>
        <div class="stat-card">
          <span class="big" id="endAccuracy">0%</span>
          <span class="lbl">First-Tap</span>
        </div>
        <div class="stat-card">
          <span class="big" id="endBestStreak">0</span>
          <span class="lbl">Best Streak</span>
        </div>
      </div>

      <div class="report-levels" id="reportLevelsGrid"></div>

      <div class="end-actions">
        <button type="button" class="btn btn-primary" id="btnPlayAgain">Play again</button>
        <a class="btn btn-secondary" id="btnBackGwistEnd" href="#">Back to GWiST</a>
      </div>
    </section>
  </main>

  <!-- FOOTER -->
  <footer class="app-footer">
    <span id="footerCredit">GWiST · Plaksha University</span>
    <a class="footer-link" id="btnBackGwistFooter" href="#">Back to GWiST ↗</a>
  </footer>
</div>

<!-- LEVEL PICKER MODAL -->
<div class="modal-backdrop" id="levelsModal" role="dialog" aria-modal="true" aria-labelledby="levelsModalTitle">
  <div class="sheet modal-card">
    <div class="section-head">
      <h2 id="levelsModalTitle">Choose a Lab</h2>
      <button type="button" class="icon-btn" id="btnCloseModal" aria-label="Close labs menu">Close</button>
    </div>
    <div class="level-grid" id="modalLevelGrid"></div>
    <div style="margin-top:14px;display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;">
      <button type="button" class="btn btn-secondary" id="btnViewReportModal" style="min-height:40px;padding:8px 14px;font-size:0.84rem;">Lab Report</button>
      <button type="button" class="btn btn-secondary" id="btnResetProgress" style="min-height:40px;padding:8px 14px;font-size:0.84rem;color:var(--bug-coral);">Reset Run</button>
    </div>
  </div>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(() => {{
  "use strict";

  const STORAGE_KEY = "gwist_debug_the_lab_v1";

  // Apply editable theme colors from GAME_DATA.theme
  function applyTheme() {{
    const map = {{
      paper: "--paper",
      paperCard: "--paper-card",
      codeBg: "--code-bg",
      ink: "--ink",
      muted: "--muted",
      lineRule: "--line-rule",
      brandTeal: "--brand-teal",
      brandCyan: "--brand-cyan",
      bugCoral: "--bug-coral",
      bugCoralSoft: "--bug-coral-soft",
      okSage: "--ok-sage",
      okSageSoft: "--ok-sage-soft",
      hintOchre: "--hint-ochre",
      hintOchreSoft: "--hint-ochre-soft",
    }};
    const root = document.documentElement.style;
    for (const [k, cssVar] of Object.entries(map)) {{
      if (GAME_DATA.theme[k]) root.setProperty(cssVar, GAME_DATA.theme[k]);
    }}
  }}

  // Populate club branding & logos
  function applyBranding() {{
    document.title = `${{GAME_DATA.meta.title}} — ${{GAME_DATA.club.name}} Plaksha`;
    el("hdrLogoGwist").src = BRAND_LOGOS.gwist;
    el("hdrLogoPlaksha").src = BRAND_LOGOS.plaksha;
    el("coverEdition").textContent = GAME_DATA.meta.edition;
    el("coverSubtitle").textContent = GAME_DATA.meta.subtitle;
    el("footerCredit").textContent = `${{GAME_DATA.club.name}} (${{GAME_DATA.club.fullName}}) · ${{GAME_DATA.club.university}}`;
    el("statLevelCount").textContent = GAME_DATA.levels.length;
    el("statPuzzleCount").textContent = totalPuzzlesCount();
    el("hintCostTag").textContent = `(-${{GAME_DATA.scoring.hintStreakCost}} streak)`;

    const wireClubLink = (anchor) => {{
      anchor.textContent = GAME_DATA.club.websiteLabel;
      anchor.href = GAME_DATA.club.websiteUrl || "#";
      const isPlaceholder = !GAME_DATA.club.websiteUrl || GAME_DATA.club.websiteUrl === "#";
      if (!isPlaceholder) {{
        anchor.target = "_blank";
        anchor.rel = "noopener noreferrer";
      }}
      anchor.onclick = (e) => {{
        if (!GAME_DATA.club.websiteUrl || GAME_DATA.club.websiteUrl === "#") {{
          e.preventDefault();
          showToast(GAME_DATA.club.placeholderToast);
        }}
      }};
    }};
    wireClubLink(el("btnBackGwistEnd"));
    wireClubLink(el("btnBackGwistFooter"));
  }}

  // Tiny DOM helper
  const el = (id) => document.getElementById(id);

  // State
  const state = {{
    levelIdx: 0,
    puzzleIdx: 0,
    score: 0,
    streak: 0,
    bestStreak: 0,
    bestSavedScore: 0,
    solvedIds: {{}},         // id -> {{ firstTry: bool }}
    foundInCurrent: [],      // 1-based line numbers found in current puzzle
    wrongInCurrent: [],      // 1-based line numbers tapped wrong in current puzzle
    hintUsedCurrent: false,
    hadWrongCurrent: false,
    puzzleStartMs: 0,
    levelStartMs: 0,
    levelFirstTry: 0,
    levelPuzzleCount: 0,
    timerHandle: null,
    soundMuted: false,
    audioCtx: null,
    currentSolved: false,
    nudgeCounter: 0,
  }};

  function totalPuzzlesCount() {{
    return GAME_DATA.levels.reduce((sum, lvl) => sum + lvl.puzzles.length, 0);
  }}

  function globalPuzzleNumber(lIdx, pIdx) {{
    let n = 0;
    for (let i = 0; i < lIdx; i++) n += GAME_DATA.levels[i].puzzles.length;
    return n + pIdx + 1;
  }}

  function currentLevel() {{ return GAME_DATA.levels[state.levelIdx]; }}
  function currentPuzzle() {{ return currentLevel().puzzles[state.puzzleIdx]; }}

  // Persistence
  function saveProgress() {{
    try {{
      const payload = {{
        levelIdx: state.levelIdx,
        puzzleIdx: state.puzzleIdx,
        score: state.score,
        streak: state.streak,
        bestStreak: state.bestStreak,
        bestSavedScore: Math.max(state.bestSavedScore, state.score),
        solvedIds: state.solvedIds,
        soundMuted: state.soundMuted,
      }};
      localStorage.setItem(STORAGE_KEY, JSON.stringify(payload));
    }} catch (_) {{}}
  }}

  function loadProgress() {{
    try {{
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return;
      const d = JSON.parse(raw);
      if (typeof d.bestSavedScore === "number") state.bestSavedScore = d.bestSavedScore;
      if (typeof d.soundMuted === "boolean") state.soundMuted = d.soundMuted;
      if (d.solvedIds && typeof d.solvedIds === "object") {{
        state.solvedIds = d.solvedIds;
        state.score = d.score || 0;
        state.streak = d.streak || 0;
        state.bestStreak = d.bestStreak || 0;
        state.levelIdx = Math.min(d.levelIdx || 0, GAME_DATA.levels.length - 1);
        state.puzzleIdx = Math.min(d.puzzleIdx || 0, GAME_DATA.levels[state.levelIdx].puzzles.length - 1);
      }}
    }} catch (_) {{}}
  }}

  // Synthesized gentle audio cues (zero external sound files)
  function playTone(kind) {{
    if (state.soundMuted) return;
    try {{
      if (!state.audioCtx) {{
        const Ctx = window.AudioContext || window.webkitAudioContext;
        if (!Ctx) return;
        state.audioCtx = new Ctx();
      }}
      const ctx = state.audioCtx;
      if (ctx.state === "suspended") ctx.resume();
      const now = ctx.currentTime;
      const beep = (freq, dur, delay = 0, type = "triangle", gainAmt = 0.08) => {{
        const osc = ctx.createOscillator();
        const g = ctx.createGain();
        osc.type = type;
        osc.frequency.setValueAtTime(freq, now + delay);
        g.gain.setValueAtTime(0.0001, now + delay);
        g.gain.exponentialRampToValueAtTime(gainAmt, now + delay + 0.012);
        g.gain.exponentialRampToValueAtTime(0.0001, now + delay + dur);
        osc.connect(g);
        g.connect(ctx.destination);
        osc.start(now + delay);
        osc.stop(now + delay + dur + 0.02);
      }};
      if (kind === "correct") {{
        beep(523.25, 0.14, 0, "triangle", 0.09);
        beep(659.25, 0.16, 0.08, "triangle", 0.09);
        beep(783.99, 0.22, 0.16, "triangle", 0.07);
      }} else if (kind === "partial") {{
        beep(493.88, 0.12, 0, "triangle", 0.08);
        beep(659.25, 0.16, 0.08, "triangle", 0.08);
      }} else if (kind === "wrong") {{
        beep(210, 0.13, 0, "sine", 0.07);
        beep(175, 0.15, 0.06, "sine", 0.06);
      }} else if (kind === "hint") {{
        beep(440, 0.12, 0, "sine", 0.05);
      }} else if (kind === "level") {{
        beep(523.25, 0.14, 0, "triangle", 0.08);
        beep(659.25, 0.14, 0.09, "triangle", 0.08);
        beep(783.99, 0.14, 0.18, "triangle", 0.08);
        beep(1046.5, 0.28, 0.27, "triangle", 0.09);
      }}
    }} catch (_) {{}}
  }}

  // Escape HTML safely
  function escHtml(s) {{
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }}

  // Clean, single-pass zero-dependency Python tokenizer
  const PY_KEYWORDS = new Set([
    "def", "return", "for", "in", "while", "if", "elif", "else",
    "and", "or", "not", "True", "False", "None", "break", "continue"
  ]);
  const PY_BUILTINS = new Set([
    "range", "len", "sum", "round", "sorted", "enumerate", "zip",
    "list", "float", "int", "min", "max"
  ]);

  function highlightPython(line) {{
    const re = /(#.*$)|('(?:\\\\.|[^'])*'|"(?:\\\\.|[^"])*")|(\\b\\d+(?:\\.\\d+)?\\b)|(\\b[A-Za-z_][A-Za-z0-9_]*\\b)/g;
    let out = "";
    let last = 0;
    let m;
    while ((m = re.exec(line)) !== null) {{
      if (m.index > last) out += escHtml(line.slice(last, m.index));
      const [tok, com, str, num, id] = m;
      if (com) {{
        out += `<span class="tok-com">${{escHtml(tok)}}</span>`;
      }} else if (str) {{
        out += `<span class="tok-str">${{escHtml(tok)}}</span>`;
      }} else if (num) {{
        out += `<span class="tok-num">${{escHtml(tok)}}</span>`;
      }} else if (id) {{
        if (PY_KEYWORDS.has(id)) {{
          out += `<span class="tok-kw">${{escHtml(tok)}}</span>`;
        }} else if (PY_BUILTINS.has(id)) {{
          out += `<span class="tok-bi">${{escHtml(tok)}}</span>`;
        }} else if (line.slice(0, m.index).trimEnd().endsWith("def")) {{
          out += `<span class="tok-fn">${{escHtml(tok)}}</span>`;
        }} else {{
          out += escHtml(tok);
        }}
      }}
      last = re.lastIndex;
    }}
    if (last < line.length) out += escHtml(line.slice(last));
    return out;
  }}

  function formatTime(sec) {{
    const s = Math.max(0, Math.floor(sec));
    const m = Math.floor(s / 60);
    const r = s % 60;
    return `${{m}}:${{r < 10 ? "0" : ""}}${{r}}`;
  }}

  function showToast(msg) {{
    const t = el("toast");
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(t._timer);
    t._timer = setTimeout(() => t.classList.remove("show"), 3200);
  }}

  function popScore(text) {{
    const d = document.createElement("div");
    d.className = "score-pop";
    d.textContent = text;
    document.body.appendChild(d);
    setTimeout(() => d.remove(), 1450);
  }}

  function pick(arr, idxHint) {{
    return arr[idxHint % arr.length];
  }}

  // Screen routing
  function showScreen(id) {{
    for (const s of document.querySelectorAll(".screen")) {{
      s.classList.toggle("active", s.id === id);
    }}
    window.scrollTo({{ top: 0, behavior: "instant" }});
    if (id !== "screenGame") stopTimer();
  }}

  // Render level grids (start screen + modal)
  function renderLevelGrid(containerId, onPick) {{
    const wrap = el(containerId);
    wrap.innerHTML = "";
    GAME_DATA.levels.forEach((lvl, idx) => {{
      const cleared = lvl.puzzles.filter((p) => state.solvedIds[p.id]).length;
      const allDone = cleared === lvl.puzzles.length;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `level-tile${{lvl.id === "boss" ? " boss" : ""}}${{allDone ? " done" : ""}}`;
      btn.innerHTML = `
        <div class="lt-top">
          <span>${{escHtml(lvl.code)}}</span>
          <span>${{cleared}}/${{lvl.puzzles.length}}</span>
        </div>
        <div class="lt-name">${{escHtml(lvl.name)}}</div>
        <div class="lt-meta">${{escHtml(lvl.subtitle)}}</div>
      `;
      btn.onclick = () => onPick(idx);
      wrap.appendChild(btn);
    }});
  }}

  function refreshStartScreen() {{
    const solvedCount = Object.keys(state.solvedIds).length;
    el("btnResume").hidden = solvedCount === 0 || solvedCount >= totalPuzzlesCount();
    if (solvedCount > 0) {{
      el("btnResume").textContent = `Resume (${{solvedCount}}/${{totalPuzzlesCount()}})`;
    }}
    const bestStamp = el("coverBestStamp");
    if (state.bestSavedScore > 0) {{
      bestStamp.hidden = false;
      bestStamp.textContent = `Best ${{state.bestSavedScore}}`;
    }} else {{
      bestStamp.hidden = true;
    }}
    renderLevelGrid("coverLevelGrid", (idx) => {{
      startLevel(idx, true);
    }});
  }}

  // Timer & friendly speed bonus
  function stopTimer() {{
    if (state.timerHandle) {{
      clearInterval(state.timerHandle);
      state.timerHandle = null;
    }}
  }}

  function currentSpeedBonus() {{
    const target = currentLevel().timeBonusSeconds || 45;
    const elapsed = (Date.now() - state.puzzleStartMs) / 1000;
    const ratio = Math.max(0, 1 - elapsed / target);
    return Math.round(ratio * GAME_DATA.scoring.maxSpeedBonus);
  }}

  function updateTimerUI() {{
    const elapsed = (Date.now() - state.puzzleStartMs) / 1000;
    const target = currentLevel().timeBonusSeconds || 45;
    const pct = Math.max(0, Math.min(100, (1 - elapsed / target) * 100));
    const bonus = currentSpeedBonus();
    el("hudTimer").textContent = formatTime(elapsed);
    const fill = el("paceFill");
    fill.style.width = `${{pct}}%`;
    fill.style.backgroundColor = pct > 40 ? "var(--brand-cyan)" : pct > 12 ? "var(--hint-ochre)" : "var(--line-rule)";
    el("paceBonusVal").textContent = bonus > 0 ? `+${{bonus}}` : "+0";
    el("paceLabel").textContent = bonus > 0 ? "Speed bonus" : "Take your time";
  }}

  function startTimer() {{
    stopTimer();
    state.puzzleStartMs = Date.now();
    updateTimerUI();
    state.timerHandle = setInterval(() => {{
      if (!state.currentSolved) updateTimerUI();
    }}, 250);
  }}

  // Render progress segments across all 7 labs
  function renderProgressBar() {{
    const track = el("levelProgressTrack");
    track.innerHTML = "";
    GAME_DATA.levels.forEach((lvl, idx) => {{
      const cleared = lvl.puzzles.filter((p) => state.solvedIds[p.id]).length;
      const pct = Math.round((cleared / lvl.puzzles.length) * 100);
      const seg = document.createElement("button");
      seg.type = "button";
      seg.className = `level-seg${{idx === state.levelIdx ? " current" : ""}}${{lvl.id === "boss" ? " boss" : ""}}`;
      seg.setAttribute("aria-label", `${{lvl.name}}: ${{cleared}} of ${{lvl.puzzles.length}} solved`);
      seg.innerHTML = `<div class="level-seg-fill" style="width:${{pct}}%"></div>`;
      seg.onclick = () => openLevelsModal();
      track.appendChild(seg);
    }});
  }}

  function updateHUD() {{
    el("hudScore").textContent = `${{state.score}} pts`;
    const streakEl = el("hudStreak");
    streakEl.textContent = state.streak >= 3 ? `Streak ${{state.streak}} ★` : `Streak ${{state.streak}}`;
    streakEl.classList.toggle("streak-hot", state.streak >= 2);
    el("hudProgressText").textContent = `${{globalPuzzleNumber(state.levelIdx, state.puzzleIdx)}} / ${{totalPuzzlesCount()}}`;
    renderProgressBar();
  }}

  function hideFeedbackBoxes() {{
    for (const id of ["hintBox", "nudgeBox", "partialBox", "solvedBox"]) {{
      el(id).classList.remove("show");
    }}
  }}

  function renderPuzzle() {{
    const lvl = currentLevel();
    const p = currentPuzzle();
    const isBoss = p.bugLines.length === 2;

    state.foundInCurrent = [];
    state.wrongInCurrent = [];
    state.hintUsedCurrent = false;
    state.hadWrongCurrent = false;
    state.currentSolved = false;

    updateHUD();

    const metaEl = el("puzzleLevelMeta");
    metaEl.textContent = `${{lvl.code}} · ${{lvl.name.toUpperCase()}} · ${{state.puzzleIdx + 1}} OF ${{lvl.puzzles.length}}`;
    metaEl.classList.toggle("boss-text", isBoss);

    el("puzzleTitle").textContent = p.title;
    // Keep the bug concept hidden until solved so the badge never spoils the answer!
    const conceptStamp = el("puzzleConceptStamp");
    conceptStamp.textContent = isBoss ? "2 Bugs" : lvl.badge;
    conceptStamp.className = `stamp ${{isBoss ? "stamp-coral" : "stamp-teal"}}`;

    const bossPips = el("bossPips");
    bossPips.hidden = !isBoss;
    if (isBoss) {{
      el("bossPipsText").textContent = "0/2 bugs";
      el("pip1").classList.remove("found");
      el("pip2").classList.remove("found");
    }}

    el("ioInput").textContent = p.input;
    el("ioExpected").textContent = p.expected;
    el("ioActual").textContent = p.actual;

    el("promptInstruction").innerHTML = isBoss
      ? "Boss Lab: tap the <strong>2 interacting lines</strong> that cause the bug."
      : "Tap the <strong>1 line</strong> with the logic bug.";

    const codeWell = el("codeWell");
    codeWell.innerHTML = "";
    p.lines.forEach((line, idx) => {{
      const lineNo = idx + 1;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "code-line";
      btn.dataset.line = String(lineNo);
      btn.setAttribute("aria-label", `Line ${{lineNo}}: ${{line.trim() || "blank line"}}`);
      btn.innerHTML = `
        <span class="ln">${{lineNo}}</span>
        <span class="src">${{highlightPython(line)}}</span>
        <span class="status-tag"></span>
      `;
      btn.onclick = () => onTapLine(lineNo, btn);
      codeWell.appendChild(btn);
    }});

    hideFeedbackBoxes();
    el("btnHint").disabled = false;
    el("btnHint").hidden = false;
    el("btnNext").hidden = true;

    showScreen("screenGame");
    startTimer();
  }}

  function onTapLine(lineNo, btnEl) {{
    if (state.currentSolved) return;
    if (state.foundInCurrent.includes(lineNo)) return;

    const p = currentPuzzle();
    const needed = p.bugLines.length;
    const isCorrectLine = p.bugLines.includes(lineNo);

    if (isCorrectLine) {{
      state.foundInCurrent.push(lineNo);
      el("nudgeBox").classList.remove("show");

      if (state.foundInCurrent.length < needed) {{
        // Boss: first of two bugs found!
        playTone("partial");
        btnEl.classList.remove("wrong");
        btnEl.classList.add("found-partial");
        btnEl.querySelector(".status-tag").textContent = "Bug 1/2";
        btnEl.disabled = true;

        el("pip1").classList.add("found");
        el("bossPipsText").textContent = "1/2 bugs";
        el("partialText").textContent = pick(GAME_DATA.messages.firstOfTwo, state.puzzleIdx);
        el("partialBox").classList.add("show");
        return;
      }}

      // Puzzle solved!
      state.currentSolved = true;
      stopTimer();
      playTone("correct");

      // Upgrade any partial highlight to full sage
      for (const b of document.querySelectorAll(".code-line")) {{
        b.disabled = true;
        const ln = Number(b.dataset.line);
        if (p.bugLines.includes(ln)) {{
          b.classList.remove("found-partial", "wrong");
          b.classList.add("found");
          b.querySelector(".status-tag").textContent = needed === 2 ? `Bug ${{p.bugLines.indexOf(ln) + 1}}` : "Bug";
        }}
      }}
      if (needed === 2) {{
        el("pip1").classList.add("found");
        el("pip2").classList.add("found");
        el("bossPipsText").textContent = "2/2 bugs";
      }}

      // Calculate score
      const alreadySolved = Boolean(state.solvedIds[p.id]);
      const firstTry = !state.hadWrongCurrent && !state.hintUsedCurrent;
      let earned = 0;

      if (!alreadySolved) {{
        const speedBonus = currentSpeedBonus();
        const bossBonus = needed === 2 ? GAME_DATA.scoring.bossBonus : 0;
        const newStreak = state.hintUsedCurrent ? Math.max(1, state.streak) : state.streak + 1;
        state.streak = newStreak;
        state.bestStreak = Math.max(state.bestStreak, state.streak);
        const streakBonus = Math.min(
          state.streak * GAME_DATA.scoring.streakBonusPerLevel,
          GAME_DATA.scoring.streakBonusCap
        );
        earned = GAME_DATA.scoring.basePoints + bossBonus + speedBonus + streakBonus;
        state.score += earned;
        state.bestSavedScore = Math.max(state.bestSavedScore, state.score);
        state.solvedIds[p.id] = {{ firstTry }};
        if (firstTry) state.levelFirstTry += 1;
        popScore(`+${{earned}} pts${{state.streak >= 2 ? ` · Streak ${{state.streak}}` : ""}}`);
      }} else {{
        popScore("Practice cleared!");
      }}

      saveProgress();
      updateHUD();

      el("partialBox").classList.remove("show");
      el("hintBox").classList.remove("show");
      el("solvedHeadline").textContent = pick(GAME_DATA.messages.correct, globalPuzzleNumber(state.levelIdx, state.puzzleIdx));
      el("solvedPointsBadge").textContent = alreadySolved ? "Replayed" : `+${{earned}} pts`;
      const solvedTag = el("solvedConceptStamp");
      solvedTag.textContent = `Bug type: ${{p.concept}}`;
      solvedTag.hidden = !p.concept;
      // Reveal the concept in the top header stamp now that the puzzle is solved
      const hdrStamp = el("puzzleConceptStamp");
      hdrStamp.textContent = p.concept;
      hdrStamp.className = "stamp stamp-sage";
      el("solvedText").textContent = p.explanation;
      el("fixPreviewCode").textContent = p.fix || "";
      el("fixPreviewWrap").hidden = !p.fix;
      el("solvedBox").classList.add("show");

      el("btnHint").hidden = true;
      const isLastInLevel = state.puzzleIdx === currentLevel().puzzles.length - 1;
      const isLastLevel = state.levelIdx === GAME_DATA.levels.length - 1;
      el("btnNext").textContent = isLastInLevel
        ? (isLastLevel ? "View Lab Report →" : "Finish Lab →")
        : "Next Puzzle →";
      el("btnNext").hidden = false;
      el("btnNext").focus({{ preventScroll: true }});
    }} else {{
      // Wrong tap — encouraging, never punishing!
      playTone("wrong");
      state.hadWrongCurrent = true;
      state.streak = 0;
      updateHUD();

      btnEl.classList.remove("wrong");
      void btnEl.offsetWidth; // restart shake
      btnEl.classList.add("wrong");
      btnEl.querySelector(".status-tag").textContent = "Not here";

      const specificNudge = p.nearMiss && p.nearMiss[String(lineNo)];
      el("nudgeText").textContent = specificNudge || pick(GAME_DATA.messages.wrong, state.nudgeCounter++);
      el("nudgeBox").classList.add("show");
    }}
  }}

  function onUseHint() {{
    if (state.currentSolved || state.hintUsedCurrent) return;
    playTone("hint");
    state.hintUsedCurrent = true;
    state.streak = Math.max(0, state.streak - GAME_DATA.scoring.hintStreakCost);
    updateHUD();

    el("hintText").textContent = currentPuzzle().hint;
    el("hintBox").classList.add("show");
    el("btnHint").disabled = true;
    showToast(GAME_DATA.messages.hintUsed);
  }}

  function startLevel(idx, freshTimer = true) {{
    state.levelIdx = idx;
    state.puzzleIdx = 0;
    state.levelFirstTry = 0;
    state.levelPuzzleCount = GAME_DATA.levels[idx].puzzles.length;
    if (freshTimer) state.levelStartMs = Date.now();
    renderPuzzle();
  }}

  function onNext() {{
    const lvl = currentLevel();
    if (state.puzzleIdx < lvl.puzzles.length - 1) {{
      state.puzzleIdx += 1;
      renderPuzzle();
      return;
    }}
    // Level complete!
    playTone("level");
    const isLastLevel = state.levelIdx === GAME_DATA.levels.length - 1;
    if (isLastLevel) {{
      showEndReport();
      return;
    }}
    const labSec = (Date.now() - state.levelStartMs) / 1000;
    el("mcStamp").textContent = `${{lvl.code}} CLEARED`;
    el("mcTitle").textContent = `${{lvl.name}} Complete!`;
    const nextLvl = GAME_DATA.levels[state.levelIdx + 1];
    el("mcSub").textContent = nextLvl.id === "boss"
      ? "Next up: Boss Lab — each snippet hides TWO interacting bugs!"
      : `Up next: ${{nextLvl.name}} — ${{nextLvl.subtitle.toLowerCase()}}.`;
    el("mcScore").textContent = state.score;
    const acc = state.levelPuzzleCount > 0
      ? Math.round((state.levelFirstTry / state.levelPuzzleCount) * 100)
      : 100;
    el("mcAccuracy").textContent = `${{acc}}%`;
    el("mcStreak").textContent = state.bestStreak;
    el("mcTime").textContent = formatTime(labSec);
    el("btnNextLevel").textContent = `Start ${{nextLvl.name}} →`;
    showScreen("screenLevelClear");
  }}

  function showEndReport() {{
    const total = totalPuzzlesCount();
    const solvedArr = Object.values(state.solvedIds);
    const solvedCount = solvedArr.length;
    const firstTryCount = solvedArr.filter((v) => v.firstTry).length;
    const acc = solvedCount > 0 ? Math.round((firstTryCount / solvedCount) * 100) : 0;

    el("endStamp").textContent = solvedCount === total ? "All Clear ★" : "Lab Report";
    el("endTitle").textContent = solvedCount === total
      ? GAME_DATA.messages.allClearHeadline
      : GAME_DATA.messages.partialClearHeadline;
    el("endSub").textContent = GAME_DATA.messages.encouragement;
    el("endScore").textContent = state.score;
    el("endSolved").textContent = `${{solvedCount}}/${{total}}`;
    el("endAccuracy").textContent = `${{acc}}%`;
    el("endBestStreak").textContent = state.bestStreak;

    const grid = el("reportLevelsGrid");
    grid.innerHTML = "";
    GAME_DATA.levels.forEach((lvl) => {{
      const c = lvl.puzzles.filter((p) => state.solvedIds[p.id]).length;
      const d = document.createElement("div");
      d.className = `report-pill${{c === lvl.puzzles.length ? " cleared" : ""}}`;
      d.innerHTML = `<strong>${{escHtml(lvl.name)}}</strong><span>${{c}}/${{lvl.puzzles.length}} solved</span>`;
      grid.appendChild(d);
    }});

    showScreen("screenEnd");
  }}

  function resetRun(goToStart = false) {{
    state.levelIdx = 0;
    state.puzzleIdx = 0;
    state.score = 0;
    state.streak = 0;
    state.bestStreak = 0;
    state.solvedIds = {{}};
    saveProgress();
    if (goToStart) {{
      refreshStartScreen();
      showScreen("screenStart");
    }} else {{
      startLevel(0, true);
    }}
  }}

  function openLevelsModal() {{
    renderLevelGrid("modalLevelGrid", (idx) => {{
      el("levelsModal").classList.remove("open");
      startLevel(idx, true);
    }});
    el("levelsModal").classList.add("open");
  }}

  // Wire controls
  el("btnHome").onclick = () => {{
    refreshStartScreen();
    showScreen("screenStart");
  }};
  el("btnStart").onclick = () => startLevel(0, true);
  el("btnResume").onclick = () => {{
    state.levelStartMs = Date.now();
    state.levelFirstTry = 0;
    state.levelPuzzleCount = currentLevel().puzzles.length;
    renderPuzzle();
  }};
  el("btnHint").onclick = onUseHint;
  el("btnNext").onclick = onNext;
  el("btnNextLevel").onclick = () => startLevel(state.levelIdx + 1, true);
  el("btnFinishEarly").onclick = showEndReport;
  el("btnPlayAgain").onclick = () => resetRun(false);
  el("btnLevels").onclick = openLevelsModal;
  el("btnCloseModal").onclick = () => el("levelsModal").classList.remove("open");
  el("levelsModal").onclick = (e) => {{
    if (e.target === el("levelsModal")) el("levelsModal").classList.remove("open");
  }};
  el("btnViewReportModal").onclick = () => {{
    el("levelsModal").classList.remove("open");
    showEndReport();
  }};
  el("btnResetProgress").onclick = () => {{
    el("levelsModal").classList.remove("open");
    resetRun(true);
    showToast("Fresh lab sheet ready!");
  }};

  // Sound toggle
  function syncSoundBtn() {{
    const btn = el("btnSound");
    btn.setAttribute("aria-pressed", String(state.soundMuted));
    btn.textContent = state.soundMuted ? "Muted" : "Sound";
  }}
  el("btnSound").onclick = () => {{
    state.soundMuted = !state.soundMuted;
    syncSoundBtn();
    saveProgress();
  }};

  // Keyboard shortcuts (bonus alongside mobile-first tap UX)
  document.addEventListener("keydown", (e) => {{
    if (el("levelsModal").classList.contains("open")) {{
      if (e.key === "Escape") el("levelsModal").classList.remove("open");
      return;
    }}
    if (!el("screenGame").classList.contains("active")) return;
    if (e.key === "h" || e.key === "H") {{
      onUseHint();
    }} else if ((e.key === "Enter" || e.key === " ") && state.currentSolved) {{
      e.preventDefault();
      onNext();
    }} else if (/^[1-9]$/.test(e.key) && !state.currentSolved) {{
      const idx = Number(e.key);
      const target = document.querySelector(`.code-line[data-line="${{idx}}"]`);
      if (target && !target.disabled) target.click();
    }}
  }});

  // Boot
  applyTheme();
  applyBranding();
  loadProgress();
  syncSoundBtn();
  refreshStartScreen();
}})();
</script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(HTML)

print(f"Built index.html ({len(HTML.encode('utf-8')):,} bytes)")

# Generates the single self-contained index.html for "Debug the Lab" (GWiST, Plaksha University)
import base64, io, json
from PIL import Image

def logo_to_data_uri(path, max_w, max_h, colors=24):
    im = Image.open(path).convert("RGBA")
    im.thumbnail((max_w, max_h), Image.LANCZOS)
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
        "code": "Lab 1",
        "name": "Basics",
        "subtitle": "Off-by-one, operators, init, and swaps",
        "badge": "Warm-up",
        "timeBonusSeconds": 35,
    },
    {
        "id": "conditions",
        "code": "Lab 2",
        "name": "Conditions",
        "subtitle": "Boolean traps, edges, and branch order",
        "badge": "Branching",
        "timeBonusSeconds": 40,
    },
    {
        "id": "loops",
        "code": "Lab 3",
        "name": "Loops",
        "subtitle": "Resets, early returns, and mutation",
        "badge": "Iteration",
        "timeBonusSeconds": 45,
    },
    {
        "id": "strings",
        "code": "Lab 4",
        "name": "Strings and data",
        "subtitle": "Slices, immutability, lists, and dicts",
        "badge": "Structures",
        "timeBonusSeconds": 45,
    },
    {
        "id": "algorithms",
        "code": "Lab 5",
        "name": "Algorithms",
        "subtitle": "Search bounds, sorting, recursion, and refs",
        "badge": "Core CS",
        "timeBonusSeconds": 55,
    },
    {
        "id": "ml",
        "code": "Lab 6",
        "name": "Numbers and ML",
        "subtitle": "Denominators, gradients, and data leakage",
        "badge": "Applied ML",
        "timeBonusSeconds": 55,
    },
    {
        "id": "boss",
        "code": "Lab 7",
        "name": "Boss lab",
        "subtitle": "Two interacting bugs per snippet",
        "badge": "2 bugs",
        "bugsPerPuzzle": 2,
        "timeBonusSeconds": 75,
    },
]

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
        "subtitle": "Each snippet runs with zero syntax errors and still prints the wrong answer. Read the test slip and tap the line that breaks the logic.",
        "edition": "Python 3 field edition",
        "version": "1.1.0",
    },
    # ------------------------------------------------------------------
    # CLUB BRANDING — Replace websiteUrl once the GWiST link is ready.
    # ------------------------------------------------------------------
    "club": {
        "name": "GWiST",
        "fullName": "Girls and Women in STEM",
        "university": "Plaksha University",
        "websiteUrl": "#",
        "websiteLabel": "Back to GWiST",
        "placeholderToast": "GWiST website URL is not set yet. Update club.websiteUrl in index.html.",
    },
    # ------------------------------------------------------------------
    # THEME COLORS — Change any hex here to re-skin the entire game.
    # Major colors sampled directly from the GWiST and Plaksha logos.
    # ------------------------------------------------------------------
    "theme": {
        "paper": "#F4E9DA",         # Warm parchment (from GWiST logo #F0E0CD)
        "paperCard": "#FFFDF8",     # Crisp ivory index card
        "codeBg": "#F7F1E7",        # Quiet ledger paper for code lines
        "ink": "#044544",           # Exact GWiST logo pine ink
        "secondary": "#325856",     # Secondary readable ink
        "muted": "#52706E",         # Captions and line numbers (AA contrast)
        "rule": "rgba(4, 69, 68, 0.16)",
        "ruleStrong": "rgba(4, 69, 68, 0.30)",
        "brandTeal": "#027978",     # Exact Plaksha canopy teal
        "brandCyan": "#03A2B5",     # Exact Plaksha lagoon cyan
        "bugInk": "#A63A3A",        # Grading-pen crimson (bugs, actual, boss)
        "bugSoft": "#F9E9E8",       # Light crimson tint
        "okInk": "#186F50",         # Botanical green (solved, expected)
        "okSoft": "#E4F3EC",        # Light sage tint
        "hintInk": "#925B08",       # Amber ink (hints, partial boss match)
        "hintSoft": "#FCF2D8",      # Light note tint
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
            "Clean catch",
            "That is the line",
            "Bug found",
            "Sharp trace",
            "Verified",
            "Exact match",
        ],
        "firstOfTwo": [
            "First bug locked in. One more interacting line to find.",
            "Good eye. Find the second line that teams up with it.",
            "Halfway solved. Trace the rest of the snippet for the second bug.",
        ],
        "wrong": [
            "That line holds up. Trace the values one step further.",
            "Not there. Compare expected output against actual output.",
            "Good check. Look closely at what changes inside each step.",
            "That line is fine. Try another line in this function.",
        ],
        "hintUsed": "Hint shown. Streak stepped back by 1.",
        "allClearHeadline": "All 7 labs complete",
        "partialClearHeadline": "Lab report",
        "encouragement": "Every bug you trace sharpens how you read code. Start a fresh run or jump back into any lab.",
    },
    "levels": LEVEL_META,
}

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
  DEBUG THE LAB — GWiST, Plaksha University
  Single self-contained HTML file (no external libraries, zero CDN calls).

  HOW TO CUSTOMIZE:
  1. Edit `GAME_DATA` below (colors, club URL, messages, levels, puzzles).
  2. Replace `club.websiteUrl: "#"` when the GWiST URL is ready.
  3. Optional: run `python scripts/verify_puzzles.py` after editing puzzles.
  =====================================================================
-->

<script>
const GAME_DATA = {game_data_json};

// Inline transparent brand marks extracted from the GWiST and Plaksha logos.
const BRAND_LOGOS = {{
  gwist: "{gwist_uri}",
  plaksha: "{plaksha_uri}",
}};
</script>

<style>
  /* -------------------------------------------------------------------
     Design tokens (synced from GAME_DATA.theme on load)
     Spacing sits on a 4px grid. Radii nest: 16px outer / 8px inner / 4px tag.
     ------------------------------------------------------------------- */
  :root {{
    --paper: #F4E9DA;
    --paper-card: #FFFDF8;
    --code-bg: #F7F1E7;
    --ink: #044544;
    --secondary: #325856;
    --muted: #52706E;
    --rule: rgba(4, 69, 68, 0.16);
    --rule-strong: rgba(4, 69, 68, 0.30);
    --brand-teal: #027978;
    --brand-cyan: #03A2B5;
    --bug-ink: #A63A3A;
    --bug-soft: #F9E9E8;
    --ok-ink: #186F50;
    --ok-soft: #E4F3EC;
    --hint-ink: #925B08;
    --hint-soft: #FCF2D8;

    --font-display: "Iowan Old Style", "Palatino Linotype", "Book Antiqua", Palatino, Georgia, serif;
    --font-sans: "Avenir Next", "Segoe UI", "Helvetica Neue", system-ui, -apple-system, sans-serif;
    --font-mono: "Cascadia Code", "JetBrains Mono", "SFMono-Regular", Menlo, Consolas, "Liberation Mono", monospace;

    --ease: cubic-bezier(0.22, 1, 0.36, 1);
    --r-sheet: 16px;
    --r-control: 8px;
    --r-tag: 4px;

    /* Subtle topographic contour pattern echoing the GWiST logo paper */
    --topo-bg: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='440' height='440' viewBox='0 0 440 440'%3E%3Cg fill='none' stroke='%23C8B296' stroke-width='1' stroke-opacity='0.30'%3E%3Cpath d='M-20 72 C64 24, 148 124, 240 70 C322 24, 386 98, 460 56'/%3E%3Cpath d='M-20 116 C78 66, 156 168, 252 114 C336 66, 396 140, 460 100'/%3E%3Cpath d='M-20 160 C90 112, 164 210, 260 156 C344 108, 404 180, 460 144'/%3E%3Cpath d='M-20 264 C68 308, 158 216, 256 268 C340 314, 388 242, 460 284'/%3E%3Cpath d='M-20 308 C78 352, 168 260, 268 312 C350 356, 398 286, 460 326'/%3E%3Cpath d='M-20 352 C88 394, 178 304, 276 356 C358 398, 406 330, 460 368'/%3E%3Cellipse cx='100' cy='210' rx='56' ry='20' transform='rotate(-8 100 210)'/%3E%3Cellipse cx='352' cy='204' rx='48' ry='18' transform='rotate(10 352 204)'/%3E%3C/g%3E%3C/svg%3E");
  }}

  *, *::before, *::after {{ box-sizing: border-box; }}

  html, body {{
    margin: 0;
    padding: 0;
    min-height: 100%;
    background-color: var(--paper);
    background-image: var(--topo-bg);
    background-size: 440px 440px;
    color: var(--ink);
    font-family: var(--font-sans);
    font-size: 16px;
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    -webkit-tap-highlight-color: transparent;
  }}

  body {{
    display: flex;
    flex-direction: column;
    min-height: 100dvh;
    padding: env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);
  }}

  :focus-visible {{
    outline: 2.5px solid var(--brand-cyan);
    outline-offset: 2px;
  }}

  .sr-only {{
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip: rect(0 0 0 0);
    white-space: nowrap;
  }}

  /* Shared single-set inline icon style (16px, 1.5 stroke) */
  .ico {{
    width: 16px;
    height: 16px;
    flex-shrink: 0;
    display: block;
    stroke: currentColor;
    fill: none;
    stroke-width: 1.65;
    stroke-linecap: round;
    stroke-linejoin: round;
  }}

  .app-shell {{
    width: 100%;
    max-width: 720px;
    margin: 0 auto;
    padding: 16px 16px 32px;
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 20px;
  }}

  @media (min-width: 640px) {{
    .app-shell {{
      padding: 24px 24px 32px;
      gap: 24px;
    }}
  }}

  /* ---------------- Top bar (quiet chrome) ---------------- */
  .topbar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding-bottom: 12px;
    border-bottom: 1px solid var(--rule-strong);
  }}

  .brand-lockup {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
    background: none;
    border: none;
    padding: 4px;
    margin: -4px;
    border-radius: var(--r-control);
    cursor: pointer;
    color: inherit;
  }}

  .brand-lockup img.logo-gwist {{ height: 22px; width: auto; display: block; }}
  .brand-lockup img.logo-plaksha {{ height: 22px; width: auto; display: block; }}

  .brand-sep {{
    width: 1px;
    height: 16px;
    background: var(--rule-strong);
  }}

  .topbar-actions {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}

  .chrome-btn {{
    appearance: none;
    height: 36px;
    padding: 0 12px;
    border: 1px solid var(--rule-strong);
    background: transparent;
    color: var(--ink);
    border-radius: var(--r-control);
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: var(--font-sans);
    font-size: 0.85rem;
    font-weight: 500;
    cursor: pointer;
    transition: background-color 140ms var(--ease), border-color 140ms var(--ease), transform 80ms var(--ease);
  }}

  .chrome-btn:hover {{ background: rgba(4, 69, 68, 0.06); border-color: var(--ink); }}
  .chrome-btn:active {{ transform: scale(0.97); }}
  .chrome-btn[aria-pressed="true"] {{ color: var(--muted); }}

  /* ---------------- Screens ---------------- */
  .screen {{ display: none; }}
  .screen.active {{
    display: flex;
    flex-direction: column;
    gap: 20px;
    animation: screenEnter 220ms var(--ease);
  }}

  @keyframes screenEnter {{
    from {{ opacity: 0; transform: translateY(6px); }}
    to {{ opacity: 1; transform: translateY(0); }}
  }}

  /* ---------------- Primary sheet (one physical surface) ---------------- */
  .sheet {{
    background: var(--paper-card);
    border: 1.5px solid var(--ink);
    border-radius: var(--r-sheet);
    box-shadow: 0 2px 0 var(--ink);
    overflow: hidden;
  }}

  .sheet-quiet {{
    background: var(--paper-card);
    border: 1px solid var(--rule-strong);
    border-radius: var(--r-sheet);
  }}

  /* ---------------- Buttons ---------------- */
  .btn {{
    appearance: none;
    min-height: 48px;
    padding: 12px 20px;
    border-radius: var(--r-control);
    border: 1.5px solid var(--ink);
    font-family: var(--font-sans);
    font-size: 0.95rem;
    font-weight: 600;
    line-height: 1.2;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    text-decoration: none;
    transition: background-color 140ms var(--ease), border-color 140ms var(--ease), color 140ms var(--ease), transform 80ms var(--ease), box-shadow 80ms var(--ease);
  }}

  .btn:active:not(:disabled) {{ transform: translateY(1px); }}
  .btn:disabled {{ opacity: 0.45; cursor: not-allowed; }}

  .btn-primary {{
    background: var(--brand-teal);
    color: #FFFDF8;
    border-color: var(--ink);
    box-shadow: 2px 2px 0 var(--ink);
  }}

  .btn-primary:hover:not(:disabled) {{ background: var(--ink); }}
  .btn-primary:active:not(:disabled) {{ transform: translate(2px, 2px); box-shadow: 0 0 0 var(--ink); }}

  .btn-secondary {{
    background: var(--paper-card);
    color: var(--ink);
    border-color: var(--rule-strong);
  }}

  .btn-secondary:hover:not(:disabled) {{ border-color: var(--ink); background: var(--code-bg); }}

  .btn-hint {{
    background: transparent;
    color: var(--ink);
    border-color: var(--rule-strong);
  }}

  .btn-hint:hover:not(:disabled) {{
    background: var(--hint-soft);
    border-color: var(--hint-ink);
  }}

  .btn-danger {{
    color: var(--bug-ink);
    border-color: var(--bug-ink);
    background: transparent;
  }}

  .btn-danger.armed {{
    background: var(--bug-soft);
  }}

  /* Quiet status tag (never screams) */
  .tag {{
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 4px 8px;
    border-radius: var(--r-tag);
    border: 1px solid currentColor;
    font-family: var(--font-sans);
    font-size: 0.78rem;
    font-weight: 500;
    line-height: 1;
    white-space: nowrap;
  }}

  .tag-teal {{ color: var(--brand-teal); background: rgba(2, 121, 120, 0.08); border-color: rgba(2, 121, 120, 0.35); }}
  .tag-bug {{ color: var(--bug-ink); background: var(--bug-soft); border-color: rgba(166, 58, 58, 0.45); }}
  .tag-ok {{ color: var(--ok-ink); background: var(--ok-soft); border-color: rgba(24, 111, 80, 0.42); }}

  /* ---------------- Cover screen ---------------- */
  .cover-sheet {{
    padding: 24px 20px;
    display: flex;
    flex-direction: column;
    gap: 20px;
  }}

  @media (min-width: 640px) {{
    .cover-sheet {{ padding: 28px 28px 24px; }}
  }}

  .cover-top-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    font-size: 0.85rem;
    color: var(--muted);
  }}

  .cover-grid {{
    display: grid;
    grid-template-columns: 1fr;
    gap: 20px;
    align-items: center;
  }}

  @media (min-width: 620px) {{
    .cover-grid {{
      grid-template-columns: 1.05fr 0.95fr;
      gap: 24px;
    }}
  }}

  .cover-title {{
    font-family: var(--font-display);
    font-size: clamp(2.1rem, 7.5vw, 2.9rem);
    font-weight: 600;
    line-height: 1.08;
    letter-spacing: -0.02em;
    margin: 0 0 12px;
    color: var(--ink);
  }}

  .cover-sub {{
    font-size: 0.96rem;
    line-height: 1.55;
    color: var(--secondary);
    margin: 0;
    max-width: 46ch;
  }}

  /* Live sample snippet (the signature moment on the cover) */
  .sample-card {{
    background: var(--code-bg);
    border: 1px solid var(--rule-strong);
    border-radius: var(--r-control);
    overflow: hidden;
    font-family: var(--font-mono);
    font-size: 0.8rem;
  }}

  .sample-head {{
    padding: 8px 12px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid var(--rule);
    font-family: var(--font-sans);
    font-size: 0.78rem;
    color: var(--muted);
  }}

  .sample-line {{
    display: flex;
    gap: 12px;
    padding: 4px 12px;
    white-space: pre;
    overflow: hidden;
    text-overflow: ellipsis;
    line-height: 1.55;
    border-left: 3px solid transparent;
  }}

  .sample-line .ln {{
    width: 12px;
    text-align: right;
    color: var(--muted);
    flex-shrink: 0;
  }}

  .sample-line.mark {{
    background: var(--bug-soft);
    border-left-color: var(--bug-ink);
  }}

  .cover-meta {{
    display: flex;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
    font-size: 0.85rem;
    color: var(--muted);
    padding-top: 12px;
    border-top: 1px solid var(--rule);
    font-variant-numeric: tabular-nums;
  }}

  .cover-meta strong {{
    color: var(--ink);
    font-weight: 600;
  }}

  .cover-actions {{
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
  }}

  .cover-actions .btn-primary {{ flex: 1 1 200px; max-width: 280px; }}

  /* Lab curriculum list (clean aligned rows) */
  .track-section {{
    padding: 20px;
  }}

  .section-head {{
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 12px;
  }}

  .section-head h2 {{
    font-family: var(--font-display);
    font-size: 1.2rem;
    font-weight: 600;
    margin: 0;
  }}

  .section-head span {{
    font-size: 0.82rem;
    color: var(--muted);
  }}

  .level-list {{
    display: grid;
    grid-template-columns: 1fr;
    border-top: 1px solid var(--rule);
  }}

  @media (min-width: 560px) {{
    .level-list {{
      grid-template-columns: 1fr 1fr;
      gap: 0 24px;
    }}
  }}

  .level-row {{
    appearance: none;
    width: 100%;
    text-align: left;
    background: transparent;
    border: none;
    border-bottom: 1px solid var(--rule);
    padding: 12px 4px;
    display: grid;
    grid-template-columns: 52px 1fr auto;
    align-items: center;
    gap: 12px;
    cursor: pointer;
    color: var(--ink);
    transition: background-color 140ms var(--ease);
  }}

  .level-row:hover {{ background: rgba(4, 69, 68, 0.04); }}

  .lr-code {{
    font-family: var(--font-mono);
    font-size: 0.78rem;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
  }}

  .level-row.boss .lr-code {{ color: var(--bug-ink); font-weight: 600; }}
  .level-row.done .lr-code {{ color: var(--ok-ink); }}

  .lr-main {{ display: flex; flex-direction: column; gap: 2px; min-width: 0; }}
  .lr-name {{ font-size: 0.96rem; font-weight: 600; line-height: 1.25; }}
  .lr-sub {{ font-size: 0.8rem; color: var(--muted); line-height: 1.3; }}

  .lr-count {{
    font-family: var(--font-mono);
    font-size: 0.8rem;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
    display: inline-flex;
    align-items: center;
    gap: 4px;
  }}

  .level-row.done .lr-count {{ color: var(--ok-ink); font-weight: 500; }}

  /* ---------------- Unframed HUD (anchored to edges) ---------------- */
  .hud {{
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}

  .hud-bar {{
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
    font-variant-numeric: tabular-nums;
  }}

  .hud-left, .hud-right {{
    display: flex;
    align-items: baseline;
    gap: 20px;
  }}

  .hud-metric {{
    display: inline-flex;
    align-items: baseline;
    gap: 6px;
  }}

  .hud-metric .val {{
    font-family: var(--font-mono);
    font-size: 1rem;
    font-weight: 600;
    color: var(--ink);
  }}

  .hud-metric .lbl {{
    font-size: 0.8rem;
    color: var(--muted);
  }}

  .hud-metric.hot .val {{ color: var(--hint-ink); }}

  /* 7-lab progress strip with shape/check distinction */
  .progress-track {{
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 4px;
  }}

  .level-seg {{
    height: 8px;
    border-radius: var(--r-tag);
    border: 1px solid var(--rule-strong);
    background: rgba(255, 253, 248, 0.7);
    overflow: hidden;
    position: relative;
    cursor: pointer;
    padding: 0;
  }}

  .level-seg-fill {{
    height: 100%;
    width: 100%;
    background: var(--brand-teal);
    transform-origin: left center;
    transform: scaleX(0);
    transition: transform 240ms var(--ease);
  }}

  .level-seg.boss .level-seg-fill {{ background: var(--bug-ink); }}
  .level-seg.current {{ border-color: var(--ink); height: 10px; margin-top: -1px; }}
  .level-seg.done .level-seg-fill {{ background: var(--ok-ink); }}

  /* Speed-bonus meter (GPU-composited transform, never animated width) */
  .pace-row {{
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 0.8rem;
    color: var(--muted);
  }}

  .pace-track {{
    flex: 1;
    height: 4px;
    border-radius: 2px;
    background: var(--rule);
    overflow: hidden;
  }}

  .pace-fill {{
    width: 100%;
    height: 100%;
    background: var(--brand-cyan);
    transform-origin: left center;
    transform: scaleX(1);
    transition: transform 220ms linear, background-color 240ms var(--ease);
  }}

  .pace-val {{
    font-family: var(--font-mono);
    font-variant-numeric: tabular-nums;
    min-width: 32px;
    text-align: right;
  }}

  /* ---------------- Active Puzzle Sheet ---------------- */
  .puzzle-head {{
    padding: 20px 20px 16px;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 12px;
    border-bottom: 1px solid var(--rule);
  }}

  .puzzle-context {{
    font-size: 0.82rem;
    color: var(--muted);
    margin-bottom: 4px;
    font-variant-numeric: tabular-nums;
  }}

  .puzzle-context.boss {{ color: var(--bug-ink); font-weight: 500; }}

  .puzzle-title {{
    font-family: var(--font-display);
    font-size: clamp(1.35rem, 4.5vw, 1.65rem);
    font-weight: 600;
    line-height: 1.2;
    margin: 0;
  }}

  .puzzle-badges {{
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 8px;
    flex-shrink: 0;
  }}

  .boss-pips {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.78rem;
    font-weight: 500;
    color: var(--bug-ink);
    font-variant-numeric: tabular-nums;
  }}

  .boss-pip {{
    width: 12px;
    height: 12px;
    border-radius: 3px;
    border: 1.5px solid var(--bug-ink);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: transparent;
    transition: background-color 180ms var(--ease), border-color 180ms var(--ease), transform 180ms var(--ease);
  }}

  .boss-pip.found {{
    background: var(--ok-ink);
    border-color: var(--ok-ink);
    color: #FFFDF8;
    transform: scale(1.08);
  }}

  /* Test slip (Input / Expected / Actual) */
  .io-slip {{
    display: grid;
    grid-template-columns: 1fr;
    background: var(--paper);
    border-bottom: 1px dashed var(--rule-strong);
  }}

  @media (min-width: 560px) {{
    .io-slip {{ grid-template-columns: 1.35fr 1fr 1fr; }}
  }}

  .io-cell {{
    padding: 12px 16px;
    border-bottom: 1px dashed var(--rule);
  }}

  .io-cell:last-child {{ border-bottom: none; }}

  @media (min-width: 560px) {{
    .io-cell {{
      border-bottom: none;
      border-right: 1px dashed var(--rule);
    }}
    .io-cell:last-child {{ border-right: none; }}
  }}

  .io-label {{
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 0.78rem;
    font-weight: 500;
    color: var(--muted);
    margin-bottom: 4px;
  }}

  .io-label.exp {{ color: var(--ok-ink); }}
  .io-label.act {{ color: var(--bug-ink); }}

  .io-val {{
    font-family: var(--font-mono);
    font-size: 0.85rem;
    font-weight: 500;
    color: var(--ink);
    word-break: break-word;
  }}

  .io-val.exp {{ color: var(--ok-ink); }}
  .io-val.act {{ color: var(--bug-ink); }}

  /* Instruction row with device-aware keycaps */
  .prompt-strip {{
    padding: 8px 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    border-bottom: 1px solid var(--rule);
    font-size: 0.84rem;
    color: var(--secondary);
  }}

  .prompt-strip strong {{ color: var(--ink); font-weight: 600; }}

  .keycaps {{
    display: none;
    align-items: center;
    gap: 6px;
    font-size: 0.75rem;
    color: var(--muted);
    white-space: nowrap;
  }}

  body.input-keyboard .keycaps {{ display: inline-flex; }}

  @media (hover: hover) and (pointer: fine) {{
    .keycaps {{ display: inline-flex; }}
  }}

  kbd {{
    font-family: var(--font-mono);
    font-size: 0.7rem;
    padding: 2px 6px;
    border-radius: 4px;
    border: 1px solid var(--rule-strong);
    background: var(--paper-card);
    color: var(--ink);
    box-shadow: 0 1px 0 var(--rule-strong);
  }}

  /* Interactive Code Lines (generous 48px tap targets) */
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
    padding: 8px 16px 8px 0;
    text-align: left;
    cursor: pointer;
    position: relative;
    border-left: 4px solid transparent;
    transition: background-color 120ms var(--ease), border-color 120ms var(--ease);
  }}

  .code-line:hover:not(:disabled) {{
    background: rgba(2, 121, 120, 0.08);
    border-left-color: var(--brand-teal);
  }}

  .code-line:focus-visible {{
    outline: none;
    background: rgba(3, 162, 181, 0.12);
    border-left-color: var(--brand-cyan);
    box-shadow: inset 0 0 0 2px var(--brand-cyan);
  }}

  .code-line:active:not(:disabled) {{
    background: rgba(2, 121, 120, 0.15);
  }}

  .code-line:disabled {{ cursor: default; }}

  .code-line .ln {{
    width: 40px;
    flex-shrink: 0;
    text-align: right;
    padding-right: 12px;
    font-family: var(--font-mono);
    font-size: 0.78rem;
    color: var(--muted);
    user-select: none;
    font-variant-numeric: tabular-nums;
  }}

  .code-line .src {{
    font-family: var(--font-mono);
    font-size: 0.875rem;
    line-height: 1.45;
    white-space: pre;
    color: var(--ink);
    padding-right: 16px;
  }}

  .code-line .state-chip {{
    position: sticky;
    right: 8px;
    margin-left: auto;
    display: none;
    align-items: center;
    gap: 4px;
    font-family: var(--font-sans);
    font-size: 0.75rem;
    font-weight: 600;
    padding: 4px 8px;
    border-radius: var(--r-tag);
    white-space: nowrap;
    flex-shrink: 0;
  }}

  .code-line.wrong {{
    background: var(--bug-soft);
    border-left: 4px dashed var(--bug-ink);
    animation: nudgeShake 240ms var(--ease);
  }}

  .code-line.wrong .state-chip {{
    display: inline-flex;
    color: var(--bug-ink);
    background: var(--paper-card);
    border: 1px solid var(--bug-ink);
  }}

  .code-line.found-partial {{
    background: var(--hint-soft);
    border-left-color: var(--hint-ink);
  }}

  .code-line.found-partial .state-chip {{
    display: inline-flex;
    color: #FFFDF8;
    background: var(--hint-ink);
  }}

  .code-line.found {{
    background: var(--ok-soft);
    border-left-color: var(--ok-ink);
  }}

  .code-line.found .state-chip {{
    display: inline-flex;
    color: #FFFDF8;
    background: var(--ok-ink);
  }}

  @keyframes nudgeShake {{
    0%, 100% {{ transform: translateX(0); }}
    25% {{ transform: translateX(-4px); }}
    60% {{ transform: translateX(4px); }}
  }}

  /* Python syntax tokens */
  .tok-kw {{ color: var(--brand-teal); font-weight: 600; }}
  .tok-fn {{ color: var(--ink); font-weight: 600; }}
  .tok-str {{ color: #8B3F2B; }}
  .tok-num {{ color: #055E74; font-weight: 500; }}
  .tok-com {{ color: var(--muted); }}
  .tok-bi {{ color: #0B5C72; }}

  /* Feedback and controls */
  .puzzle-footer {{
    padding: 16px 20px 20px;
    border-top: 1px solid var(--rule);
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}

  .note-box {{
    border-radius: var(--r-control);
    padding: 12px 16px;
    font-size: 0.9rem;
    line-height: 1.5;
    border: 1px solid var(--rule-strong);
    display: none;
  }}

  .note-box.show {{
    display: block;
    animation: screenEnter 180ms var(--ease);
  }}

  .note-box.hint, .note-box.partial {{
    background: var(--hint-soft);
    border-color: rgba(146, 91, 8, 0.45);
  }}

  .note-box.nudge {{
    background: var(--bug-soft);
    border-color: rgba(166, 58, 58, 0.45);
  }}

  .note-box.solved {{
    background: var(--ok-soft);
    border-color: rgba(24, 111, 80, 0.45);
  }}

  .note-head {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    font-size: 0.84rem;
    font-weight: 600;
    margin-bottom: 4px;
  }}

  .note-head-left {{ display: inline-flex; align-items: center; gap: 6px; }}
  .note-box.solved .note-head {{ color: var(--ok-ink); }}
  .note-box.nudge .note-head {{ color: var(--bug-ink); }}
  .note-box.hint .note-head, .note-box.partial .note-head {{ color: var(--hint-ink); }}

  .note-pts {{
    font-family: var(--font-mono);
    font-size: 0.8rem;
    font-variant-numeric: tabular-nums;
  }}

  .fix-preview {{
    margin-top: 12px;
    background: var(--paper-card);
    border: 1px dashed rgba(24, 111, 80, 0.55);
    border-radius: 6px;
    padding: 8px 12px;
    font-family: var(--font-mono);
    font-size: 0.8rem;
    color: var(--ink);
    white-space: pre-wrap;
    overflow-x: auto;
  }}

  .fix-lbl {{
    display: block;
    font-family: var(--font-sans);
    font-size: 0.72rem;
    font-weight: 500;
    color: var(--ok-ink);
    margin-bottom: 4px;
  }}

  .controls-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
  }}

  .controls-row .btn {{ min-height: 44px; padding: 10px 16px; font-size: 0.9rem; }}
  .controls-row .btn-primary {{ margin-left: auto; min-width: 152px; }}

  /* ---------------- Level Complete and End Report ---------------- */
  .milestone-sheet {{
    padding: 28px 24px;
    display: flex;
    flex-direction: column;
    gap: 20px;
  }}

  .milestone-title {{
    font-family: var(--font-display);
    font-size: clamp(1.75rem, 5.5vw, 2.25rem);
    font-weight: 600;
    margin: 0;
    line-height: 1.12;
  }}

  .milestone-sub {{
    color: var(--secondary);
    font-size: 0.96rem;
    line-height: 1.5;
    margin: 0;
    max-width: 50ch;
  }}

  /* Unboxed stat row separated by hairlines */
  .stats-row {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    border-top: 1px solid var(--rule);
    border-bottom: 1px solid var(--rule);
  }}

  @media (min-width: 520px) {{
    .stats-row {{ grid-template-columns: repeat(4, 1fr); }}
  }}

  .stat-item {{
    padding: 16px 12px;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }}

  .stat-item .big {{
    font-family: var(--font-mono);
    font-size: 1.5rem;
    font-weight: 600;
    color: var(--ink);
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
  }}

  .stat-item .lbl {{
    font-size: 0.8rem;
    color: var(--muted);
  }}

  .report-levels {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
    gap: 8px;
  }}

  .report-item {{
    padding: 8px 12px;
    border-radius: var(--r-control);
    border: 1px solid var(--rule);
    background: var(--code-bg);
    font-size: 0.82rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    font-variant-numeric: tabular-nums;
  }}

  .report-item.cleared {{
    border-color: rgba(24, 111, 80, 0.45);
    background: var(--ok-soft);
    color: var(--ok-ink);
  }}

  .end-actions {{
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
  }}

  .end-actions .btn {{ flex: 1 1 180px; max-width: 240px; }}

  /* ---------------- Labs Modal (focus-trapped) ---------------- */
  .modal-backdrop {{
    position: fixed;
    inset: 0;
    background: rgba(4, 69, 68, 0.42);
    display: none;
    align-items: flex-end;
    justify-content: center;
    padding: 12px;
    z-index: 40;
  }}

  .modal-backdrop.open {{ display: flex; }}

  @media (min-width: 560px) {{
    .modal-backdrop {{ align-items: center; }}
  }}

  .modal-card {{
    width: 100%;
    max-width: 600px;
    max-height: 84dvh;
    overflow-y: auto;
    padding: 20px;
    animation: screenEnter 180ms var(--ease);
  }}

  .modal-footer {{
    margin-top: 16px;
    padding-top: 16px;
    border-top: 1px solid var(--rule);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
  }}

  .modal-footer-left {{ display: flex; gap: 8px; flex-wrap: wrap; }}

  /* ---------------- Toast ---------------- */
  .toast {{
    position: fixed;
    bottom: 24px;
    left: 50%;
    transform: translateX(-50%) translateY(12px);
    background: var(--ink);
    color: #FFFDF8;
    padding: 10px 16px;
    border-radius: var(--r-control);
    font-size: 0.86rem;
    line-height: 1.4;
    max-width: calc(100vw - 32px);
    text-align: center;
    opacity: 0;
    pointer-events: none;
    transition: opacity 180ms var(--ease), transform 180ms var(--ease);
    z-index: 60;
  }}

  .toast.show {{
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }}

  /* ---------------- Footer ---------------- */
  .app-footer {{
    margin-top: auto;
    padding-top: 16px;
    border-top: 1px solid var(--rule);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    font-size: 0.82rem;
    color: var(--muted);
  }}

  .footer-link {{
    color: var(--brand-teal);
    font-weight: 500;
    text-decoration: underline;
    text-underline-offset: 3px;
    background: none;
    border: none;
    padding: 0;
    font-family: inherit;
    font-size: inherit;
    cursor: pointer;
  }}

  /* Reduced motion — both OS preference and in-game toggle */
  body.reduced-motion *,
  body.reduced-motion *::before,
  body.reduced-motion *::after {{
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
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

<div class="app-shell" id="appShell">

  <!-- TOP BAR -->
  <header class="topbar">
    <button type="button" class="brand-lockup" id="btnHome" aria-label="Return to Debug the Lab home">
      <img class="logo-gwist" id="hdrLogoGwist" alt="GWiST" />
      <span class="brand-sep" aria-hidden="true"></span>
      <img class="logo-plaksha" id="hdrLogoPlaksha" alt="Plaksha University" />
    </button>

    <div class="topbar-actions">
      <button type="button" class="chrome-btn" id="btnLevels" aria-label="Open labs list">
        <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h10"/></svg>
        <span>Labs</span>
      </button>
      <button type="button" class="chrome-btn" id="btnSound" aria-label="Toggle sound effects" aria-pressed="false">
        <svg class="ico" id="soundIcon" viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4V5z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>
        <span id="soundLabel">Sound</span>
      </button>
    </div>
  </header>

  <!-- SCREEN 1: COVER -->
  <main class="screen active" id="screenStart">
    <section class="sheet cover-sheet">
      <div class="cover-top-row">
        <span id="coverEdition">Python 3 field edition</span>
        <span class="tag tag-teal" id="coverBestStamp" hidden>Best 0</span>
      </div>

      <div class="cover-grid">
        <div>
          <h1 class="cover-title">Debug the Lab</h1>
          <p class="cover-sub" id="coverSubtitle"></p>
        </div>

        <div class="sample-card" aria-hidden="true">
          <div class="sample-head">
            <span>Example snippet</span>
            <span style="color:var(--bug-ink)">Tap line 3</span>
          </div>
          <div class="sample-line"><span class="ln">1</span><span><span class="tok-kw">def</span> <span class="tok-fn">sum_to_n</span>(n):</span></div>
          <div class="sample-line"><span class="ln">2</span><span>    total = <span class="tok-num">0</span></span></div>
          <div class="sample-line mark"><span class="ln">3</span><span>    <span class="tok-kw">for</span> i <span class="tok-kw">in</span> <span class="tok-bi">range</span>(<span class="tok-num">1</span>, n):</span></div>
          <div class="sample-line"><span class="ln">4</span><span>        total += i</span></div>
        </div>
      </div>

      <div class="cover-meta">
        <span><strong id="statLevelCount">7</strong> labs</span>
        <span><strong id="statPuzzleCount">42</strong> puzzles</span>
        <span><strong>2 bugs</strong> per boss snippet</span>
      </div>

      <div class="cover-actions">
        <button type="button" class="btn btn-primary" id="btnStart">
          <span>Start lab</span>
          <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>
        </button>
        <button type="button" class="btn btn-secondary" id="btnResume" hidden>Resume</button>
      </div>
    </section>

    <section class="sheet-quiet track-section">
      <div class="section-head">
        <h2>Lab track</h2>
        <span>Choose any starting level</span>
      </div>
      <div class="level-list" id="coverLevelGrid"></div>
    </section>
  </main>

  <!-- SCREEN 2: ACTIVE PUZZLE -->
  <main class="screen" id="screenGame">
    <div class="hud">
      <div class="hud-bar">
        <div class="hud-left">
          <span class="hud-metric"><span class="val" id="hudScore">0</span><span class="lbl">pts</span></span>
          <span class="hud-metric" id="hudStreakWrap"><span class="val" id="hudStreak">0</span><span class="lbl">streak</span></span>
        </div>
        <div class="hud-right">
          <span class="hud-metric"><span class="val" id="hudTimer">0:00</span><span class="lbl">elapsed</span></span>
          <span class="hud-metric"><span class="val" id="hudProgressText">1/42</span></span>
        </div>
      </div>

      <div class="progress-track" id="levelProgressTrack" aria-label="Progress across all labs"></div>

      <div class="pace-row">
        <span id="paceLabel">Speed bonus</span>
        <div class="pace-track" aria-hidden="true">
          <div class="pace-fill" id="paceFill"></div>
        </div>
        <span class="pace-val" id="paceBonusVal">+40</span>
      </div>
    </div>

    <article class="sheet">
      <header class="puzzle-head">
        <div>
          <div class="puzzle-context" id="puzzleLevelMeta">Lab 1, Basics — puzzle 1 of 6</div>
          <h2 class="puzzle-title" id="puzzleTitle">Puzzle title</h2>
        </div>
        <div class="puzzle-badges">
          <span class="tag tag-teal" id="puzzleConceptStamp">Warm-up</span>
          <div class="boss-pips" id="bossPips" hidden>
            <span id="bossPipsText">0/2 found</span>
            <span class="boss-pip" id="pip1" aria-hidden="true"></span>
            <span class="boss-pip" id="pip2" aria-hidden="true"></span>
          </div>
        </div>
      </header>

      <div class="io-slip">
        <div class="io-cell">
          <span class="io-label">
            <svg class="ico" viewBox="0 0 24 24" style="width:13px;height:13px;color:var(--brand-cyan)" aria-hidden="true"><circle cx="12" cy="12" r="7"/></svg>
            <span>Input</span>
          </span>
          <div class="io-val" id="ioInput">-</div>
        </div>
        <div class="io-cell">
          <span class="io-label exp">
            <svg class="ico" viewBox="0 0 24 24" style="width:13px;height:13px" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>
            <span>Expected</span>
          </span>
          <div class="io-val exp" id="ioExpected">-</div>
        </div>
        <div class="io-cell">
          <span class="io-label act">
            <svg class="ico" viewBox="0 0 24 24" style="width:13px;height:13px" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
            <span>Actual</span>
          </span>
          <div class="io-val act" id="ioActual">-</div>
        </div>
      </div>

      <div class="prompt-strip">
        <span id="promptInstruction">Tap the <strong>1 line</strong> with the logic bug</span>
        <span class="keycaps" aria-hidden="true">
          <kbd>↑↓</kbd><span>move</span>
          <kbd>Enter</kbd><span>select</span>
          <kbd>H</kbd><span>hint</span>
        </span>
      </div>

      <div class="code-well" id="codeWell" role="group" aria-label="Code lines"></div>

      <div class="puzzle-footer">
        <div class="note-box hint" id="hintBox" role="status">
          <div class="note-head">
            <span class="note-head-left">
              <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.1V17h6v-.2c0-.8.4-1.6 1-2.1A7 7 0 0 0 12 2z"/></svg>
              <span>Hint</span>
            </span>
          </div>
          <div id="hintText"></div>
        </div>

        <div class="note-box nudge" id="nudgeBox" role="status">
          <div class="note-head">
            <span class="note-head-left">
              <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 8v5m0 4h.01"/><circle cx="12" cy="12" r="9"/></svg>
              <span>Try another line</span>
            </span>
          </div>
          <div id="nudgeText"></div>
        </div>

        <div class="note-box partial" id="partialBox" role="status">
          <div class="note-head">
            <span class="note-head-left">
              <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>
              <span>Bug 1 of 2 found</span>
            </span>
          </div>
          <div id="partialText"></div>
        </div>

        <div class="note-box solved" id="solvedBox" role="status">
          <div class="note-head">
            <span class="note-head-left">
              <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>
              <span id="solvedHeadline">Bug found</span>
            </span>
            <span class="note-pts" id="solvedPointsBadge">+100 pts</span>
          </div>
          <div style="margin-bottom:8px;">
            <span class="tag tag-ok" id="solvedConceptStamp"></span>
          </div>
          <div id="solvedText"></div>
          <div class="fix-preview" id="fixPreviewWrap">
            <span class="fix-lbl">Clean fix</span>
            <span id="fixPreviewCode"></span>
          </div>
        </div>

        <div class="controls-row">
          <button type="button" class="btn btn-hint" id="btnHint">
            <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.1V17h6v-.2c0-.8.4-1.6 1-2.1A7 7 0 0 0 12 2z"/></svg>
            <span>Hint</span>
            <span style="color:var(--muted);font-weight:400;font-size:0.8rem" id="hintCostTag">(-1 streak)</span>
          </button>
          <button type="button" class="btn btn-primary" id="btnNext" hidden>
            <span id="btnNextLabel">Next puzzle</span>
            <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>
          </button>
        </div>
      </div>
    </article>
  </main>

  <!-- SCREEN 3: LEVEL COMPLETE -->
  <main class="screen" id="screenLevelClear">
    <section class="sheet milestone-sheet">
      <div>
        <span class="tag tag-ok" id="mcStamp">Lab 1 cleared</span>
      </div>
      <h2 class="milestone-title" id="mcTitle">Basics complete</h2>
      <p class="milestone-sub" id="mcSub"></p>

      <div class="stats-row">
        <div class="stat-item"><span class="big" id="mcScore">0</span><span class="lbl">Total score</span></div>
        <div class="stat-item"><span class="big" id="mcAccuracy">100%</span><span class="lbl">First try</span></div>
        <div class="stat-item"><span class="big" id="mcStreak">0</span><span class="lbl">Best streak</span></div>
        <div class="stat-item"><span class="big" id="mcTime">0:00</span><span class="lbl">Lab time</span></div>
      </div>

      <div class="end-actions">
        <button type="button" class="btn btn-primary" id="btnNextLevel">
          <span id="btnNextLevelLabel">Next lab</span>
          <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>
        </button>
        <button type="button" class="btn btn-secondary" id="btnFinishEarly">View report</button>
      </div>
    </section>
  </main>

  <!-- SCREEN 4: FINAL REPORT -->
  <main class="screen" id="screenEnd">
    <section class="sheet milestone-sheet">
      <div>
        <span class="tag tag-teal" id="endStamp">Lab report</span>
      </div>
      <h2 class="milestone-title" id="endTitle">All 7 labs complete</h2>
      <p class="milestone-sub" id="endSub"></p>

      <div class="stats-row">
        <div class="stat-item"><span class="big" id="endScore">0</span><span class="lbl">Score</span></div>
        <div class="stat-item"><span class="big" id="endSolved">0/42</span><span class="lbl">Solved</span></div>
        <div class="stat-item"><span class="big" id="endAccuracy">0%</span><span class="lbl">First try</span></div>
        <div class="stat-item"><span class="big" id="endBestStreak">0</span><span class="lbl">Best streak</span></div>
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
    <span id="footerCredit">GWiST, Plaksha University</span>
    <a class="footer-link" id="btnBackGwistFooter" href="#">Back to GWiST</a>
  </footer>
</div>

<!-- LABS MODAL (focus-trapped, restores focus on close) -->
<div class="modal-backdrop" id="levelsModal" role="dialog" aria-modal="true" aria-labelledby="levelsModalTitle">
  <div class="sheet modal-card">
    <div class="section-head">
      <h2 id="levelsModalTitle">Labs</h2>
      <button type="button" class="chrome-btn" id="btnCloseModal" aria-label="Close labs menu">
        <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
        <span>Close</span>
      </button>
    </div>
    <div class="level-list" id="modalLevelGrid"></div>
    <div class="modal-footer">
      <div class="modal-footer-left">
        <button type="button" class="btn btn-secondary" id="btnViewReportModal" style="min-height:40px;padding:8px 12px;font-size:0.84rem;">Report</button>
        <button type="button" class="btn btn-secondary" id="btnMotionToggle" aria-pressed="false" style="min-height:40px;padding:8px 12px;font-size:0.84rem;">Motion: On</button>
      </div>
      <button type="button" class="btn btn-danger" id="btnResetProgress" style="min-height:40px;padding:8px 12px;font-size:0.84rem;">Reset run</button>
    </div>
  </div>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(() => {{
  "use strict";

  const STORAGE_KEY = "gwist_debug_the_lab_v2";
  const el = (id) => document.getElementById(id);

  // Inline crisp check/x/half icons for code line status chips (color is never alone)
  const ICO_CHECK = '<svg class="ico" viewBox="0 0 24 24" style="width:12px;height:12px" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';
  const ICO_X = '<svg class="ico" viewBox="0 0 24 24" style="width:12px;height:12px" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  const ICO_HALF = '<svg class="ico" viewBox="0 0 24 24" style="width:12px;height:12px" aria-hidden="true"><path d="M12 4v16M4 12h8"/></svg>';

  const state = {{
    levelIdx: 0,
    puzzleIdx: 0,
    score: 0,
    displayedScore: 0,
    streak: 0,
    bestStreak: 0,
    bestSavedScore: 0,
    solvedIds: {{}},
    foundInCurrent: [],
    hintUsedCurrent: false,
    hadWrongCurrent: false,
    puzzleStartMs: 0,
    levelStartMs: 0,
    levelFirstTry: 0,
    levelPuzzleCount: 0,
    lastDisplayedSec: -1,
    timerHandle: null,
    soundMuted: false,
    reducedMotion: false,
    audioCtx: null,
    currentSolved: false,
    nudgeCounter: 0,
    modalOpener: null,
    resetArmedTimer: null,
    resetArmed: false,
    lastToastMsg: "",
    lastToastAt: 0,
    screenStack: ["screenStart"],
  }};

  function applyTheme() {{
    const map = {{
      paper: "--paper",
      paperCard: "--paper-card",
      codeBg: "--code-bg",
      ink: "--ink",
      secondary: "--secondary",
      muted: "--muted",
      rule: "--rule",
      ruleStrong: "--rule-strong",
      brandTeal: "--brand-teal",
      brandCyan: "--brand-cyan",
      bugInk: "--bug-ink",
      bugSoft: "--bug-soft",
      okInk: "--ok-ink",
      okSoft: "--ok-soft",
      hintInk: "--hint-ink",
      hintSoft: "--hint-soft",
    }};
    const root = document.documentElement.style;
    for (const [k, cssVar] of Object.entries(map)) {{
      if (GAME_DATA.theme[k]) root.setProperty(cssVar, GAME_DATA.theme[k]);
    }}
  }}

  function applyBranding() {{
    document.title = `${{GAME_DATA.meta.title}} — ${{GAME_DATA.club.name}} Plaksha`;
    el("hdrLogoGwist").src = BRAND_LOGOS.gwist;
    el("hdrLogoPlaksha").src = BRAND_LOGOS.plaksha;
    el("coverEdition").textContent = GAME_DATA.meta.edition;
    el("coverSubtitle").textContent = GAME_DATA.meta.subtitle;
    el("footerCredit").textContent = `${{GAME_DATA.club.name}} (${{GAME_DATA.club.fullName}}), ${{GAME_DATA.club.university}}`;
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

  function saveProgress() {{
    try {{
      localStorage.setItem(STORAGE_KEY, JSON.stringify({{
        levelIdx: state.levelIdx,
        puzzleIdx: state.puzzleIdx,
        score: state.score,
        streak: state.streak,
        bestStreak: state.bestStreak,
        bestSavedScore: Math.max(state.bestSavedScore, state.score),
        solvedIds: state.solvedIds,
        soundMuted: state.soundMuted,
        reducedMotion: state.reducedMotion,
      }}));
    }} catch (_) {{}}
  }}

  function loadProgress() {{
    try {{
      // Support seamless load from v1 if present
      const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem("gwist_debug_the_lab_v1");
      if (!raw) return;
      const d = JSON.parse(raw);
      if (typeof d.bestSavedScore === "number") state.bestSavedScore = d.bestSavedScore;
      if (typeof d.soundMuted === "boolean") state.soundMuted = d.soundMuted;
      if (typeof d.reducedMotion === "boolean") state.reducedMotion = d.reducedMotion;
      if (d.solvedIds && typeof d.solvedIds === "object") {{
        state.solvedIds = d.solvedIds;
        state.score = d.score || 0;
        state.displayedScore = state.score;
        state.streak = d.streak || 0;
        state.bestStreak = d.bestStreak || 0;
        state.levelIdx = Math.min(d.levelIdx || 0, GAME_DATA.levels.length - 1);
        state.puzzleIdx = Math.min(d.puzzleIdx || 0, GAME_DATA.levels[state.levelIdx].puzzles.length - 1);
      }}
    }} catch (_) {{}}
  }}

  // Synthesized audio feedback (zero external files)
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

  function escHtml(s) {{
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }}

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
      if (com) out += `<span class="tok-com">${{escHtml(tok)}}</span>`;
      else if (str) out += `<span class="tok-str">${{escHtml(tok)}}</span>`;
      else if (num) out += `<span class="tok-num">${{escHtml(tok)}}</span>`;
      else if (id) {{
        if (PY_KEYWORDS.has(id)) out += `<span class="tok-kw">${{escHtml(tok)}}</span>`;
        else if (PY_BUILTINS.has(id)) out += `<span class="tok-bi">${{escHtml(tok)}}</span>`;
        else if (line.slice(0, m.index).trimEnd().endsWith("def")) out += `<span class="tok-fn">${{escHtml(tok)}}</span>`;
        else out += escHtml(tok);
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

  // Toast with 500ms dedupe
  function showToast(msg) {{
    const now = Date.now();
    if (msg === state.lastToastMsg && now - state.lastToastAt < 500) return;
    state.lastToastMsg = msg;
    state.lastToastAt = now;
    const t = el("toast");
    t.textContent = msg;
    t.classList.add("show");
    clearTimeout(t._timer);
    t._timer = setTimeout(() => t.classList.remove("show"), 2600);
  }}

  function pick(arr, idxHint) {{ return arr[idxHint % arr.length]; }}

  // Smooth score count-up (skips when reduced motion is enabled)
  function animateScoreTo(target) {{
    if (state.reducedMotion || window.matchMedia("(prefers-reduced-motion: reduce)").matches || target === state.displayedScore) {{
      state.displayedScore = target;
      el("hudScore").textContent = String(target);
      return;
    }}
    const startVal = state.displayedScore;
    const startAt = performance.now();
    const dur = 420;
    function tick(now) {{
      const t = Math.min(1, (now - startAt) / dur);
      const eased = 1 - Math.pow(1 - t, 3);
      state.displayedScore = Math.round(startVal + (target - startVal) * eased);
      el("hudScore").textContent = String(state.displayedScore);
      if (t < 1 && state.displayedScore !== state.score) {{
        requestAnimationFrame(tick);
      }} else {{
        state.displayedScore = state.score;
        el("hudScore").textContent = String(state.score);
      }}
    }}
    requestAnimationFrame(tick);
  }}

  // Screen stack with deterministic focus on open
  function showScreen(id, focusTargetId) {{
    for (const s of document.querySelectorAll(".screen")) {{
      s.classList.toggle("active", s.id === id);
    }}
    state.screenStack = [id];
    window.scrollTo({{ top: 0, behavior: "instant" }});
    if (id !== "screenGame") stopTimer();
    if (focusTargetId) {{
      const f = el(focusTargetId);
      if (f) f.focus({{ preventScroll: true }});
    }}
  }}

  function renderLevelRows(containerId, onPick) {{
    const wrap = el(containerId);
    wrap.innerHTML = "";
    GAME_DATA.levels.forEach((lvl, idx) => {{
      const cleared = lvl.puzzles.filter((p) => state.solvedIds[p.id]).length;
      const allDone = cleared === lvl.puzzles.length;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `level-row${{lvl.id === "boss" ? " boss" : ""}}${{allDone ? " done" : ""}}`;
      btn.dataset.levelIdx = String(idx);
      btn.innerHTML = `
        <span class="lr-code">${{escHtml(lvl.code)}}</span>
        <span class="lr-main">
          <span class="lr-name">${{escHtml(lvl.name)}}</span>
          <span class="lr-sub">${{escHtml(lvl.subtitle)}}</span>
        </span>
        <span class="lr-count">${{allDone ? ICO_CHECK : ""}}<span>${{cleared}}/${{lvl.puzzles.length}}</span></span>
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
    renderLevelRows("coverLevelGrid", (idx) => startLevel(idx, true));
  }}

  // Timer: DOM text updates only when whole second changes; bar uses scaleX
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
    const secInt = Math.floor(elapsed);
    const target = currentLevel().timeBonusSeconds || 45;
    const ratio = Math.max(0, Math.min(1, 1 - elapsed / target));
    const bonus = currentSpeedBonus();

    if (secInt !== state.lastDisplayedSec) {{
      state.lastDisplayedSec = secInt;
      el("hudTimer").textContent = formatTime(secInt);
      el("paceBonusVal").textContent = bonus > 0 ? `+${{bonus}}` : "+0";
      el("paceLabel").textContent = bonus > 0 ? "Speed bonus" : "Take your time";
    }}
    const fill = el("paceFill");
    fill.style.transform = `scaleX(${{ratio.toFixed(4)}})`;
    fill.style.backgroundColor = ratio > 0.4 ? "var(--brand-cyan)" : ratio > 0.12 ? "var(--hint-ink)" : "var(--rule-strong)";
  }}

  function startTimer() {{
    stopTimer();
    state.lastDisplayedSec = -1;
    state.puzzleStartMs = Date.now();
    updateTimerUI();
    state.timerHandle = setInterval(() => {{
      if (!state.currentSolved) updateTimerUI();
    }}, 250);
  }}

  function renderProgressBar() {{
    const track = el("levelProgressTrack");
    track.innerHTML = "";
    GAME_DATA.levels.forEach((lvl, idx) => {{
      const cleared = lvl.puzzles.filter((p) => state.solvedIds[p.id]).length;
      const ratio = cleared / lvl.puzzles.length;
      const seg = document.createElement("button");
      seg.type = "button";
      const allDone = cleared === lvl.puzzles.length;
      seg.className = `level-seg${{idx === state.levelIdx ? " current" : ""}}${{lvl.id === "boss" ? " boss" : ""}}${{allDone ? " done" : ""}}`;
      seg.setAttribute("aria-label", `${{lvl.name}}: ${{cleared}} of ${{lvl.puzzles.length}} solved`);
      seg.innerHTML = `<div class="level-seg-fill" style="transform:scaleX(${{ratio.toFixed(3)}})"></div>`;
      seg.onclick = () => openLevelsModal();
      track.appendChild(seg);
    }});
  }}

  function updateHUD() {{
    el("hudScore").textContent = String(state.displayedScore);
    el("hudStreak").textContent = String(state.streak);
    el("hudStreakWrap").classList.toggle("hot", state.streak >= 2);
    el("hudProgressText").textContent = `${{globalPuzzleNumber(state.levelIdx, state.puzzleIdx)}}/${{totalPuzzlesCount()}}`;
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
    state.hintUsedCurrent = false;
    state.hadWrongCurrent = false;
    state.currentSolved = false;
    state.displayedScore = state.score;

    updateHUD();

    const metaEl = el("puzzleLevelMeta");
    metaEl.textContent = `${{lvl.code}}, ${{lvl.name}} — puzzle ${{state.puzzleIdx + 1}} of ${{lvl.puzzles.length}}`;
    metaEl.classList.toggle("boss", isBoss);

    el("puzzleTitle").textContent = p.title;
    // Keep bug concept hidden until solved so the badge never gives away the answer.
    const conceptStamp = el("puzzleConceptStamp");
    conceptStamp.textContent = isBoss ? "2 bugs" : lvl.badge;
    conceptStamp.className = `tag ${{isBoss ? "tag-bug" : "tag-teal"}}`;

    const bossPips = el("bossPips");
    bossPips.hidden = !isBoss;
    if (isBoss) {{
      el("bossPipsText").textContent = "0/2 found";
      el("pip1").classList.remove("found");
      el("pip2").classList.remove("found");
      el("pip1").innerHTML = "";
      el("pip2").innerHTML = "";
    }}

    el("ioInput").textContent = p.input;
    el("ioExpected").textContent = p.expected;
    el("ioActual").textContent = p.actual;

    el("promptInstruction").innerHTML = isBoss
      ? "Boss lab: tap the <strong>2 interacting lines</strong> that break the output"
      : "Tap the <strong>1 line</strong> with the logic bug";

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
        <span class="state-chip"></span>
      `;
      btn.onclick = () => onTapLine(lineNo, btn);
      codeWell.appendChild(btn);
    }});

    hideFeedbackBoxes();
    el("btnHint").disabled = false;
    el("btnHint").hidden = false;
    el("btnNext").hidden = true;

    showScreen("screenGame");
    const firstLine = codeWell.querySelector(".code-line");
    if (firstLine && document.body.classList.contains("input-keyboard")) {{
      firstLine.focus({{ preventScroll: true }});
    }}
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
        playTone("partial");
        btnEl.classList.remove("wrong");
        btnEl.classList.add("found-partial");
        btnEl.querySelector(".state-chip").innerHTML = `${{ICO_HALF}}<span>1/2</span>`;
        btnEl.disabled = true;

        el("pip1").classList.add("found");
        el("pip1").innerHTML = '<svg class="ico" viewBox="0 0 24 24" style="width:9px;height:9px;stroke-width:3"><path d="M5 12l5 5 9-10"/></svg>';
        el("bossPipsText").textContent = "1/2 found";
        el("partialText").textContent = pick(GAME_DATA.messages.firstOfTwo, state.puzzleIdx);
        el("partialBox").classList.add("show");
        return;
      }}

      // Solved
      state.currentSolved = true;
      stopTimer();
      playTone("correct");

      for (const b of document.querySelectorAll(".code-line")) {{
        b.disabled = true;
        const ln = Number(b.dataset.line);
        if (p.bugLines.includes(ln)) {{
          b.classList.remove("found-partial", "wrong");
          b.classList.add("found");
          const label = needed === 2 ? `Bug ${{p.bugLines.indexOf(ln) + 1}}` : "Bug";
          b.querySelector(".state-chip").innerHTML = `${{ICO_CHECK}}<span>${{label}}</span>`;
        }}
      }}
      if (needed === 2) {{
        ["pip1", "pip2"].forEach((id) => {{
          el(id).classList.add("found");
          el(id).innerHTML = '<svg class="ico" viewBox="0 0 24 24" style="width:9px;height:9px;stroke-width:3"><path d="M5 12l5 5 9-10"/></svg>';
        }});
        el("bossPipsText").textContent = "2/2 found";
      }}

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
      }}

      saveProgress();
      updateHUD();
      animateScoreTo(state.score);

      el("partialBox").classList.remove("show");
      el("hintBox").classList.remove("show");
      el("solvedHeadline").textContent = pick(GAME_DATA.messages.correct, globalPuzzleNumber(state.levelIdx, state.puzzleIdx));
      el("solvedPointsBadge").textContent = alreadySolved ? "Practice" : `+${{earned}} pts`;
      el("solvedConceptStamp").textContent = `Bug type: ${{p.concept}}`;
      const hdrStamp = el("puzzleConceptStamp");
      hdrStamp.textContent = p.concept;
      hdrStamp.className = "tag tag-ok";

      el("solvedText").textContent = p.explanation;
      el("fixPreviewCode").textContent = p.fix || "";
      el("fixPreviewWrap").hidden = !p.fix;
      el("solvedBox").classList.add("show");

      el("btnHint").hidden = true;
      const isLastInLevel = state.puzzleIdx === currentLevel().puzzles.length - 1;
      const isLastLevel = state.levelIdx === GAME_DATA.levels.length - 1;
      el("btnNextLabel").textContent = isLastInLevel
        ? (isLastLevel ? "View report" : "Finish lab")
        : "Next puzzle";
      el("btnNext").hidden = false;
      el("btnNext").focus({{ preventScroll: true }});
    }} else {{
      playTone("wrong");
      state.hadWrongCurrent = true;
      state.streak = 0;
      updateHUD();

      btnEl.classList.remove("wrong");
      void btnEl.offsetWidth;
      btnEl.classList.add("wrong");
      btnEl.querySelector(".state-chip").innerHTML = `${{ICO_X}}<span>Try again</span>`;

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
    playTone("level");
    const isLastLevel = state.levelIdx === GAME_DATA.levels.length - 1;
    if (isLastLevel) {{
      showEndReport();
      return;
    }}
    const labSec = (Date.now() - state.levelStartMs) / 1000;
    const nextLvl = GAME_DATA.levels[state.levelIdx + 1];
    el("mcStamp").textContent = `${{lvl.code}} cleared`;
    el("mcTitle").textContent = `${{lvl.name}} complete`;
    el("mcSub").textContent = nextLvl.id === "boss"
      ? "Next is Boss lab. Each snippet hides two interacting bugs."
      : `Next is ${{nextLvl.name}}: ${{nextLvl.subtitle.toLowerCase()}}.`;
    el("mcScore").textContent = String(state.score);
    const acc = state.levelPuzzleCount > 0
      ? Math.round((state.levelFirstTry / state.levelPuzzleCount) * 100)
      : 100;
    el("mcAccuracy").textContent = `${{acc}}%`;
    el("mcStreak").textContent = String(state.bestStreak);
    el("mcTime").textContent = formatTime(labSec);
    el("btnNextLevelLabel").textContent = `Start ${{nextLvl.name}}`;
    showScreen("screenLevelClear", "btnNextLevel");
  }}

  function showEndReport() {{
    const total = totalPuzzlesCount();
    const solvedArr = Object.values(state.solvedIds);
    const solvedCount = solvedArr.length;
    const firstTryCount = solvedArr.filter((v) => v.firstTry).length;
    const acc = solvedCount > 0 ? Math.round((firstTryCount / solvedCount) * 100) : 0;

    el("endStamp").textContent = solvedCount === total ? "All labs cleared" : "Lab report";
    el("endTitle").textContent = solvedCount === total
      ? GAME_DATA.messages.allClearHeadline
      : GAME_DATA.messages.partialClearHeadline;
    el("endSub").textContent = GAME_DATA.messages.encouragement;
    el("endScore").textContent = String(state.score);
    el("endSolved").textContent = `${{solvedCount}}/${{total}}`;
    el("endAccuracy").textContent = `${{acc}}%`;
    el("endBestStreak").textContent = String(state.bestStreak);

    const grid = el("reportLevelsGrid");
    grid.innerHTML = "";
    GAME_DATA.levels.forEach((lvl) => {{
      const c = lvl.puzzles.filter((p) => state.solvedIds[p.id]).length;
      const done = c === lvl.puzzles.length;
      const d = document.createElement("div");
      d.className = `report-item${{done ? " cleared" : ""}}`;
      d.innerHTML = `<span>${{escHtml(lvl.name)}}</span><strong>${{c}}/${{lvl.puzzles.length}}</strong>`;
      grid.appendChild(d);
    }});

    showScreen("screenEnd", "btnPlayAgain");
  }}

  function disarmReset() {{
    state.resetArmed = false;
    clearTimeout(state.resetArmedTimer);
    const btn = el("btnResetProgress");
    btn.classList.remove("armed");
    btn.textContent = "Reset run";
  }}

  function resetRun(goToStart = false) {{
    disarmReset();
    state.levelIdx = 0;
    state.puzzleIdx = 0;
    state.score = 0;
    state.displayedScore = 0;
    state.streak = 0;
    state.bestStreak = 0;
    state.solvedIds = {{}};
    saveProgress();
    if (goToStart) {{
      refreshStartScreen();
      showScreen("screenStart", "btnStart");
    }} else {{
      startLevel(0, true);
    }}
  }}

  // Focus-trapped modal with inert background & focus restore
  function openLevelsModal() {{
    state.modalOpener = document.activeElement;
    disarmReset();
    renderLevelRows("modalLevelGrid", (idx) => {{
      closeLevelsModal(false);
      startLevel(idx, true);
    }});
    el("levelsModal").classList.add("open");
    el("appShell").inert = true;
    const activeRow = el("modalLevelGrid").querySelector(`.level-row[data-level-idx="${{state.levelIdx}}"]`)
      || el("modalLevelGrid").querySelector(".level-row");
    if (activeRow) activeRow.focus();
  }}

  function closeLevelsModal(restoreFocus = true) {{
    el("levelsModal").classList.remove("open");
    el("appShell").inert = false;
    disarmReset();
    if (restoreFocus && state.modalOpener && typeof state.modalOpener.focus === "function") {{
      state.modalOpener.focus();
    }}
  }}

  function syncSoundBtn() {{
    const btn = el("btnSound");
    btn.setAttribute("aria-pressed", String(state.soundMuted));
    el("soundLabel").textContent = state.soundMuted ? "Muted" : "Sound";
    el("soundIcon").innerHTML = state.soundMuted
      ? '<path d="M11 5 6 9H3v6h3l5 4V5z"/><path d="M16 9l5 6m0-6-5 6"/>'
      : '<path d="M11 5 6 9H3v6h3l5 4V5z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/>';
  }}

  function syncMotionBtn() {{
    document.body.classList.toggle("reduced-motion", state.reducedMotion);
    const btn = el("btnMotionToggle");
    btn.setAttribute("aria-pressed", String(state.reducedMotion));
    btn.textContent = state.reducedMotion ? "Motion: Reduced" : "Motion: On";
  }}

  // Wire UI controls
  el("btnHome").onclick = () => {{
    refreshStartScreen();
    showScreen("screenStart", "btnStart");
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
  el("btnCloseModal").onclick = () => closeLevelsModal(true);
  el("levelsModal").onclick = (e) => {{
    if (e.target === el("levelsModal")) closeLevelsModal(true);
  }};
  el("btnViewReportModal").onclick = () => {{
    closeLevelsModal(false);
    showEndReport();
  }};
  el("btnMotionToggle").onclick = () => {{
    state.reducedMotion = !state.reducedMotion;
    syncMotionBtn();
    saveProgress();
  }};
  // 2-step confirmation for destructive reset
  el("btnResetProgress").onclick = () => {{
    if (!state.resetArmed) {{
      state.resetArmed = true;
      const btn = el("btnResetProgress");
      btn.classList.add("armed");
      btn.textContent = "Confirm reset";
      clearTimeout(state.resetArmedTimer);
      state.resetArmedTimer = setTimeout(disarmReset, 3000);
      return;
    }}
    closeLevelsModal(false);
    resetRun(true);
    showToast("Progress cleared");
  }};
  el("btnSound").onclick = () => {{
    state.soundMuted = !state.soundMuted;
    syncSoundBtn();
    saveProgress();
  }};

  // Device-aware input hints + full keyboard navigation
  document.addEventListener("pointerdown", () => {{
    document.body.classList.remove("input-keyboard");
  }}, {{ passive: true }});

  document.addEventListener("keydown", (e) => {{
    document.body.classList.add("input-keyboard");

    // Modal focus trap + Esc close
    if (el("levelsModal").classList.contains("open")) {{
      if (e.key === "Escape") {{
        e.preventDefault();
        closeLevelsModal(true);
        return;
      }}
      if (e.key === "Tab") {{
        const focusable = Array.from(el("levelsModal").querySelectorAll("button, a[href]"))
          .filter((n) => !n.disabled && n.offsetParent !== null);
        if (!focusable.length) return;
        const first = focusable[0];
        const last = focusable[focusable.length - 1];
        if (e.shiftKey && document.activeElement === first) {{
          e.preventDefault();
          last.focus();
        }} else if (!e.shiftKey && document.activeElement === last) {{
          e.preventDefault();
          first.focus();
        }}
      }}
      return;
    }}

    if (!el("screenGame").classList.contains("active")) return;

    if (e.key === "h" || e.key === "H") {{
      onUseHint();
    }} else if (e.key === "Escape") {{
      openLevelsModal();
    }} else if ((e.key === "ArrowDown" || e.key === "ArrowUp") && !state.currentSolved) {{
      const lines = Array.from(document.querySelectorAll(".code-line:not(:disabled)"));
      if (!lines.length) return;
      e.preventDefault();
      const idx = lines.indexOf(document.activeElement);
      const next = e.key === "ArrowDown"
        ? (idx < 0 ? 0 : (idx + 1) % lines.length)
        : (idx <= 0 ? lines.length - 1 : idx - 1);
      lines[next].focus();
    }} else if ((e.key === "Enter" || e.key === " ") && state.currentSolved) {{
      e.preventDefault();
      onNext();
    }} else if (/^[1-9]$/.test(e.key) && !state.currentSolved) {{
      const target = document.querySelector(`.code-line[data-line="${{e.key}}"]`);
      if (target && !target.disabled) target.click();
    }}
  }});

  // Boot
  applyTheme();
  applyBranding();
  loadProgress();
  syncSoundBtn();
  syncMotionBtn();
  refreshStartScreen();
}})();
</script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(HTML)

print(f"Built index.html ({len(HTML.encode('utf-8')):,} bytes)")

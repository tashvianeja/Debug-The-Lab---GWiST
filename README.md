# Debug the Lab — GWiST × Plaksha University

A fun, smart, mobile-first **"spot the logic bug"** coding game built for **GWiST (Girls & Women in STEM) at Plaksha University**.

Every snippet runs without syntax errors — it just produces the wrong answer. Your job is to inspect the **Input**, **Expected**, and **Actual** outputs, then tap the buggy line!

---

## Quick Play

Open [`index.html`](index.html) in any browser on your phone or laptop.  
No server, no install, no internet connection required — the entire game lives inside a single self-contained HTML file with zero external libraries or CDN requests.

### Highlights
- **Random mix by default across 5 question sets = 210 verified Python puzzles (30 per lab)**
  - Every new game randomly draws 6 unique puzzles per lab from the 30-puzzle pool (avoiding recently seen puzzles), so replays stay fresh automatically.
  - Players can also switch anytime between **Random**, **Set A (Classic)**, **Set B (Campus)**, **Set C (Field)**, **Set D (Studio)**, and **Set E (Sprint)** from the cover screen or **Labs** menu.
  - Progress is saved independently per mode in `localStorage`.
  1. **Basics** — off-by-one, wrong initialisation, wrong operator, swapped variables, precedence, comparisons
  2. **Conditions** — `and`/`or` mix-ups, inverted checks, branch order, edge cases, De Morgan's trap, `if` vs `elif`
  3. **Loops** — accumulator resets, early return, infinite loops, mutating while looping, premature `break`, stale outer state
  4. **Strings & Data** — slice bounds, case sensitivity, dict overwrites, `append` vs `extend`, string immutability, grouping
  5. **Algorithms** — binary search bounds, sorting direction, recursion base case, copy vs reference, merge leftovers, state updates
  6. **Numbers & ML** — wrong denominator, integer division, flipped gradient descent sign, data leakage, MSE missing square, precision vs recall
  7. **Boss Lab** — **2-tap mechanic**: each snippet hides **two interacting bugs**; tap both lines to solve!
- **Mobile-first & encouraging** — generous 48px tap targets, friendly per-puzzle speed-bonus timer (never kicks you out or punishes), unlimited retries with near-miss nudges, optional Hint button (`-1 streak`), and a synthesized sound toggle.
- **Anti-generic *Editorial Lab Notebook* design** — warm parchment topographic paper and deep pine ink sampled straight from the GWiST logo, accented with Plaksha University's canopy teal and lagoon cyan.
- **100% offline & GitHub Pages ready** — both club logos are embedded as crisp, compact transparent PNGs inside `index.html`.

---

## Customizing the Game (No Logic Changes Needed)

Open [`index.html`](index.html) and scroll to the `GAME_DATA` block near the very top of the file:

### 1. Add the GWiST Website URL
```js
club: {
  name: "GWiST",
  fullName: "Girls & Women in STEM",
  university: "Plaksha University",
  websiteUrl: "https://your-gwist-link-here", // ← replace "#"
  websiteLabel: "Back to GWiST",
}
```
While `websiteUrl` is `"#"`, clicking **Back to GWiST** shows a friendly placeholder notice instead of jumping to the top of the page.

### 2. Change Colors Anytime
Every major color lives in `GAME_DATA.theme` (and mirrors CSS custom properties at the top of `<style>`). Updating any hex value automatically re-themes the entire game on load:

| Key | Default | Source |
|---|---|---|
| `paper` | `#F4E9DA` | Derived from GWiST logo parchment (`#F0E0CD`) |
| `ink` | `#044544` | Exact GWiST logo pine ink |
| `brandTeal` | `#027978` | Exact Plaksha logo canopy teal |
| `brandCyan` | `#03A2B5` | Exact Plaksha logo lagoon cyan |
| `bugCoral` | `#C84B31` | Bug stamp & Boss Lab accent |
| `okSage` | `#1D7A57` | Solved / expected output accent |
| `hintOchre` | `#B5710A` | Hints & hot streak accent |

### 3. Edit or Add Puzzles
Add entries inside `GAME_DATA.levels[i].puzzles`. Each puzzle specifies `id`, `title`, `concept`, `lines`, `bugLines` (1-based line numbers), `input`, `expected`, `actual`, `hint`, `explanation`, `fix`, and optional `nearMiss` tips.

---

## Keyboard Shortcuts (Bonus)
While tap is primary, desktop players can also use:
- `1`–`9` — select a code line
- `H` — unlock hint
- `Enter` / `Space` — advance to the next puzzle after solving
- `Esc` — close the Labs modal

---

## Project Structure

```text
.
├── index.html                  # Self-contained single-file game (GitHub Pages entry)
├── assets/
│   ├── gwist-logo.jpg          # Original GWiST logo provided by club
│   ├── plaksha-logo.png        # Original Plaksha mark provided by club
│   ├── gwist-wordmark-transparent.png
│   └── plaksha-mark-transparent.png
├── scripts/
│   ├── verify_puzzles.py       # Runs all 42 Set A buggy & fixed Python snippets
│   ├── verified_puzzles.json   # Verified Set A puzzle source
│   ├── verify_set_b.py         # Runs all 42 Set B (Campus) buggy & fixed snippets
│   ├── verified_set_b.json     # Verified Set B puzzle source
│   ├── verify_set_c.py         # Runs all 42 Set C (Field) buggy & fixed snippets
│   ├── verified_set_c.json     # Verified Set C puzzle source
│   ├── verify_set_d.py         # Runs all 42 Set D (Studio) buggy & fixed snippets
│   ├── verified_set_d.json     # Verified Set D puzzle source
│   ├── verify_set_e.py         # Runs all 42 Set E (Sprint) buggy & fixed snippets
│   ├── verified_set_e.json     # Verified Set E puzzle source
│   ├── build_html.py           # Original single-set HTML generator (reference)
│   └── audit_html.py           # Checks zero external URLs, JS syntax, and data integrity
├── docs/
│   ├── DESIGN.md               # Visual system, brand tokens & anti-AI-slop rationale
│   ├── PUZZLES.md              # Full 42-puzzle curriculum table & bug taxonomy
│   └── CONTRIBUTING.md         # Club contributor guide for adding puzzles or themes
└── .gitignore
```

---

## Verification Scripts

To verify that every puzzle executes cleanly in Python and produces its exact documented outputs:

```bash
python scripts/verify_puzzles.py
python scripts/verify_set_b.py
python scripts/verify_set_c.py
python scripts/verify_set_d.py
python scripts/verify_set_e.py
python scripts/audit_html.py
```

---

## Deploying to GitHub Pages

1. Push this folder to a GitHub repository.
2. Open **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**, branch `main`, folder `/ (root)`.
4. Your game will be live immediately at `https://<username>.github.io/<repo>/`.

---

Built with care for **GWiST × Plaksha University**.

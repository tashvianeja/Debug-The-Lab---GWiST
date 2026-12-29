# Debug the Lab

A browser game for GWiST (Girls and Women in STEM) at Plaksha University. Each round shows a short Python snippet that runs but returns the wrong answer. Tap the broken line to fix it.

To play, open `index.html` in a browser. There is nothing to install, and it works offline.

## How it plays

- **Play** is a 7-puzzle run with one puzzle from each lab.
- **Labs** are 6-puzzle runs on one topic: basics, conditions, loops, strings and data, algorithms, numbers and ML, and the boss lab. Boss snippets have two bugs.
- **The scope** shows a noisy signal while the code is broken and a clean one once it is fixed.
- **Streaks** charge a score multiplier: ×2 at 3 in a row and ×3 at 5. A wrong tap or a skip resets it.
- **Hint** gives a clue and **Scan** rules out half of the lines that are fine. Each costs 30 points.
- **The time bar** adds up to 50 points for speed. When it runs out you can keep playing.
- **Stars:** 3 for solving every puzzle first try without Hint or Scan. 2 if you miss at most one and get half of them first try. 1 for solving half.

Puzzles don't repeat within a lab until you have seen all 30. The browser saves progress and unfinished runs.

Keyboard: `1` to `9` or the arrow keys pick a line, `H` is Hint, `S` is Scan and `Esc` returns to the lab map.

## Change things

- **GWiST website link:** set `websiteUrl` in `js/config.js`. The footer link is hidden until you do.
- **Scoring, timers, ranks, lab names and colours:** also in `js/config.js`.
- **Puzzles:** see [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## Files

```text
index.html           page structure
css/style.css        all styling
js/config.js         settings
js/puzzles.js        puzzle data, generated
js/game.js           game code
assets/              logos, icon and fonts
scripts/             puzzle sources, checks and the puzzle build
docs/                design notes, contributor guide, answer list
```

## Put it online with GitHub Pages

In the repository, open Settings, then Pages. Choose "Deploy from a branch", then `main` and `/ (root)`.

The fonts (Orbitron, Chakra Petch and JetBrains Mono) use the SIL Open Font License. Copies are in `assets/fonts/`.

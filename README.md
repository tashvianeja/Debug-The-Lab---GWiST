# Debug the Lab

A browser game for GWiST (Girls and Women in STEM) at Plaksha University. A short Python snippet is wired to a bomb. Tap the broken line before the fuse runs out, or press **Ship to Prod** if the code has no bug.

To play, open `index.html` in a browser. There is nothing to install, and it works offline.

## How it plays

- **The fuse** is 45 seconds, or 75 for boss snippets. Tapping a line that is fine burns 10 seconds.
- **Bluff rounds** have no bug, so the right move is to ship. Shipping a real bug sets the bomb off.
- **Daily sprint** is five snippets, the same five for everyone that day. Share the result as a 🟩🟥 grid with your total time. You get one sprint a day.
- **Survival** gives you 3 server health hearts and an endless run. Each explosion costs a heart, the fuse gets shorter and every fifth round is a boss.
- **Labs** are 6 rounds on one topic, with one or two bluffs. 3 stars means every round was right first time with no lifelines.
- **Streaks** multiply your points: ×2 at 3 in a row and ×3 at 5.

After each round you get the technical reason and an incident report on the disaster you prevented or caused.

## Lifelines

- **console.log()** shows what each variable held as the code ran.
- **Unit Test** runs the example and shows expected against received.
- **Rubber Duck** dims half of the snippet's lines, all of them safe.

You get one of each in Daily and Survival, and two of each in a lab. Survival adds one more of each every 5 rounds you get right.

Keyboard: `1` to `9` or the arrow keys pick a line, `S` ships, `C`, `T` and `D` use the lifelines, and `Esc` returns to the lab map.

## Change things

- **GWiST website link:** set `websiteUrl` in `js/config.js`. The footer link is hidden until you do.
- **Scoring, fuse lengths, hearts, ranks, lab names and colours:** also in `js/config.js`.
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

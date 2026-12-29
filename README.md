# Debug the Lab

A browser game for GWiST (Girls and Women in STEM) at Plaksha University. The lab tower has lost power, and every floor has bombs wired to short Python snippets. Cut the wire on the broken line before the fuse runs out, or press **Ship to Prod** if the code has no bug.

To play, open `index.html` in a browser. There is nothing to install, and it works offline.

## How it plays

- **The tower** has seven floors, from Basics to the Boss lab. Each floor has 3 to 5 sets of 5 rounds. Get at least 3 right to open the next set, and clear every set to power the floor and take the lift up. The last set on a floor ends with a boss.
- **The fuse** is 45 seconds, or 75 for boss snippets, which have two bugs. Cutting the wrong wire burns 10 seconds. A new player's first round has no timer.
- **Bluff rounds** have no bug, so the right move is to ship. Shipping a real bug sets the bomb off.
- **Daily sprint** is five snippets, the same five for everyone that day. The game offers it each time it opens until you finish it. Share the result as a grid with your total time: green for right first time, amber if you needed a second go or a lifeline, red for a miss.
- **Survival** gives you 3 hearts and an endless run. Each explosion costs a heart, the fuse gets shorter and every fifth round is a boss.
- **Stars, streaks and badges:** 3 stars means a whole set right first time with no lifelines. Points are doubled at 3 in a row and tripled at 5. There are 12 badges.

After each round you get the technical reason and an incident report on the disaster you prevented or caused.

## Lifelines

- **console.log()** shows what each variable held as the code ran.
- **Unit Test** runs the example and shows expected against received.
- **Rubber Duck** dims half of the snippet's lines, all of them safe.

You get one of each per run. Survival adds one more of each every 5 rounds you get right.

Keyboard: `1` to `9` or the arrow keys pick a line, `S` ships, `C`, `T` and `D` use the lifelines, and `Esc` goes back.

## Change things

- **GWiST website link:** set `websiteUrl` in `js/config.js`. The link in Settings is hidden until you do.
- **Scoring, fuse lengths, hearts, ranks, floor names, colours and number of sets:** also in `js/config.js`.
- **Puzzles:** see [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## Files

```text
index.html           page structure
css/style.css        all styling
js/config.js         settings
js/puzzles.js        puzzle data, generated
js/art.js            every drawing, as SVG
js/game.js           game code
assets/              logos, icon and fonts
scripts/             puzzle sources, checks and the puzzle build
docs/                design notes, contributor guide, answer list
```

## Put it online with GitHub Pages

In the repository, open Settings, then Pages. Choose "Deploy from a branch", then `main` and `/ (root)`.

The fonts (Tektur, Chakra Petch and JetBrains Mono) use the SIL Open Font License. Copies are in `assets/fonts/`.

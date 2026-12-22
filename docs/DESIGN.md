# Design System — Debug the Lab

## Visual Direction

*Debug the Lab* is designed as a printed engineering lab sheet on warm parchment paper, anchored by the exact colors from the GWiST and Plaksha University logos.

### Core Choices
- **Authentic daylight palette**: Warm parchment paper (`#F4E9DA`) and deep pine ink (`#044544`) from GWiST, accented with Plaksha's canopy teal (`#027978`) and lagoon cyan (`#03A2B5`). No dark-neon backgrounds or hue gradients.
- **Offline typography pairing**:
  - Display headings: `Iowan Old Style / Palatino Linotype / Georgia`
  - UI labels and prose: `Avenir Next / Segoe UI / Helvetica Neue`
  - Code, line numbers, I/O values, and numeric counters (`tabular-nums`): `Cascadia Code / JetBrains Mono / SFMono-Regular / Menlo`
- **4px spacing grid & nested radii**: All paddings, gaps, and control heights follow 4px steps (`4, 8, 12, 16, 20, 24, 32, 48px`). Outer sheets use `16px`, inner controls `8px`, and inline tags `4px`.
- **Quiet chrome**: Subtle hairline borders (`rgba(4, 69, 68, 0.16)`) carry secondary structure, keeping crisp borders and hard offset shadows reserved for the primary active lab sheet and primary action button.
- **Uniform icons**: One inline SVG set (`16px`, `1.65px` stroke, `currentColor`) across every control and status indicator. No decorative emojis.
- **Plain, direct copy**: Sentence case across labels, active-voice buttons, zero exclamation marks in UI chrome, and zero filler slogans.

---

## Color Tokens

All tokens live in both `:root` inside `<style>` and `GAME_DATA.theme` inside `<script>` in `index.html`.

| Token | Value | Role |
|---|---|---|
| `--paper` | `#F4E9DA` | Global parchment backdrop (from GWiST `#F0E0CD`) |
| `--paper-card` | `#FFFDF8` | Ivory index-card surface |
| `--code-bg` | `#F7F1E7` | Ledger paper well for Python snippets |
| `--ink` | `#044544` | Exact GWiST wordmark ink |
| `--secondary` | `#325856` | Supporting body text |
| `--muted` | `#52706E` | Captions, line numbers, secondary metadata |
| `--rule` | `rgba(4, 69, 68, 0.16)` | Quiet hairline dividers |
| `--rule-strong` | `rgba(4, 69, 68, 0.30)` | Control outlines |
| `--brand-teal` | `#027978` | Exact Plaksha upper canopy teal (primary CTA, keywords) |
| `--brand-cyan` | `#03A2B5` | Exact Plaksha lower root cyan (speed bar, focus ring) |
| `--bug-ink` | `#A63A3A` | Grading-pen crimson (actual output, wrong tap, boss tag) |
| `--bug-soft` | `#F9E9E8` | Light crimson wash |
| `--ok-ink` | `#186F50` | Botanical green (expected output, solved line) |
| `--ok-soft` | `#E4F3EC` | Light green wash |
| `--hint-ink` | `#925B08` | Amber ink (hints, partial 1/2 boss catch, active streak) |
| `--hint-soft` | `#FCF2D8` | Light amber wash |

---

## Game UI & UX Standards

- **Unframed HUD**: Score, streak, timer, and puzzle index sit cleanly along the top edge without enclosing every stat in separate rounded boxes, letting the code sheet own the center of the viewport.
- **No spoiler tags**: While solving, the header tag displays only the neutral lab badge (for example `Warm-up`, `Core CS`, or `2 bugs`). The exact bug concept is revealed only after solving inside the explanation card.
- **Color never carries meaning alone**: Every state pairs color with a distinct icon/shape and label (`Expected` + checkmark, `Actual` + cross, `Try again` + dashed border + cross, `1/2` + half marker, `Bug` + solid border + check).
- **Keyboard & focus navigation**: Full `ArrowUp`/`ArrowDown` line selection, `1–9` direct line tap, `H` for hint, `Enter`/`Space` to advance after solving, `Esc` to open/close the Labs modal. Modals mark the background `inert`, trap `Tab` focus inside, and restore focus to the opener on close.
- **Device-aware prompts**: Keycaps display for keyboard/fine-pointer users and hide on touchscreens.
- **Safe areas & mobile-first**: Respects all four `env(safe-area-inset-*)` edges with minimum `48px` tall interactive code rows and horizontal scrolling preserving Python indentation.
- **Error prevention & non-punishing timer**: Speed-bonus bar uses GPU-composited `transform: scaleX()` and never locks out the player. Destructive `Reset run` requires a 2-step confirmation click (`Reset run` → `Confirm reset`).
- **Motion & accessibility**: Single easing curve (`cubic-bezier(0.22, 1, 0.36, 1)`), no looping/bouncy animations, respects `prefers-reduced-motion`, and includes an explicit `Motion: On / Reduced` toggle in the Labs menu. Timer text updates only once per whole second.
- **Zero external requests**: Logos are embedded as compact transparent PNG data URIs (~5 KB combined). No CDN stylesheets or external libraries.

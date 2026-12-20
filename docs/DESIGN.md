# Design System — Editorial Lab Notebook

## Aesthetic Direction

*Debug the Lab* uses an **Editorial Lab Notebook** visual identity inspired directly by the GWiST logo's warm topographic parchment and deep botanical pine ink, paired with Plaksha University's teal-and-cyan tree emblem.

### Why This Avoids Generic "AI Slop" UI
Guided by Anthropic's `frontend-design` principles:
- **Warm daylight canvas instead of dark-neon gradients**: Avoids the overused `#0f172a` slate backdrop and purple-to-indigo SaaS gradients.
- **Characterful typography pairing (offline-only)**:
  - Display / headings: `Iowan Old Style / Palatino Linotype / Georgia` (editorial serif warmth)
  - UI / copy: `Avenir Next / Segoe UI / Helvetica Neue` (clean humanist sans, avoiding default Roboto)
  - Code / stamps / I/O: `Cascadia Code / JetBrains Mono / SFMono-Regular / Menlo` (tabular monospace)
- **Print-inspired tactile craft**: `1.5px` pine-ink outlines, flat hard offset shadows (`2px 2px 0` / `4px 4px 0`), dashed tear-off ledger dividers, rotated rubber-stamp badges (`BOSS`, `TAP THE BUG`), and delicate topographic contour SVG background texture echoing the GWiST logo.
- **High-contrast legibility**: Light ledger code background makes Python snippets effortless to scan on phones outdoors or at a campus booth.

---

## Color Tokens

Major brand colors were sampled directly from the uploaded GWiST and Plaksha logos. Supporting semantic colors are small accents chosen to stay harmonious and pass WCAG AA contrast.

### Major Brand Tokens
| Token | Hex | Role |
|---|---|---|
| `--paper` | `#F4E9DA` | Global parchment background (from GWiST `#F0E0CD`) |
| `--paper-card` | `#FFFBF4` | Ivory index-card surfaces |
| `--code-bg` | `#F8F1E7` | Ledger paper well for Python snippets |
| `--ink` | `#044544` | Exact GWiST wordmark ink; borders, primary text, offset shadows |
| `--brand-teal` | `#027978` | Exact Plaksha upper canopy teal; primary buttons, keywords, progress |
| `--brand-cyan` | `#03A2B5` | Exact Plaksha lower root cyan; speed-bonus bar, input dot, focus rings |

### Supporting UI & Feedback Tokens
| Token | Hex | Role |
|---|---|---|
| `--muted` | `#476462` | Line numbers, captions, secondary labels |
| `--line-rule` | `#CDBBA5` | Notebook rules, subtle dividers |
| `--bug-coral` | `#C84B31` | Actual output, wrong-tap nudge, Boss Lab seal |
| `--bug-coral-soft` | `#FCEAE5` | Soft wash for wrong guess / Boss tiles |
| `--ok-sage` | `#1D7A57` | Expected output, solved line stamp |
| `--ok-sage-soft` | `#E3F5ED` | Soft wash for solved states |
| `--hint-ochre` | `#B5710A` | Hints, partial 1/2 Boss catch, hot streak chip |
| `--hint-ochre-soft` | `#FEF4DC` | Sticky-note wash |

All tokens are defined in **both** `:root` inside `<style>` and `GAME_DATA.theme` inside `<script>` so club members can re-skin the game in one place.

---

## Mobile-First & Accessibility Decisions

- **Minimum tap target**: Every code line button is at least `48px` tall with generous padding and horizontal scroll preserving Python indentation.
- **No hover-only UI**: All cues, labels, and line feedback work identically on touchscreens.
- **Encouraging tone**: Timer tracks elapsed time and a shrinking speed-bonus bar — it never locks the player out or triggers a punishing "Game Over".
- **No spoiler tags**: While solving, the header stamp shows only the neutral lab badge (e.g., `Warm-Up`, `Core CS`, or `2 Bugs` for Boss) — the exact bug `concept` tag is revealed *only after* the puzzle is solved inside the explanation card.
- **Reduced motion**: Respects `prefers-reduced-motion: reduce`.
- **Keyboard support**: `1–9`, `H`, `Enter`/`Space`, and `Esc` plus visible cyan focus rings.
- **Zero external requests**: Logos are embedded as quantized transparent PNG data URIs (~5 KB combined). No webfont CDNs or analytics scripts.

---

## Synthesized Sound Feedback

Short Web Audio API cues give tactile feedback without shipping audio files:
- `correct`: gentle ascending C5–E5–G5 triangle arpeggio
- `partial` (Boss 1/2): soft B4–E5 chime
- `wrong`: gentle muted wood-tap (never harsh buzzer)
- `hint`: light A4 pencil blip
- `level`: bright C5–E5–G5–C6 fanfare

Players can mute/unmute anytime from the header; preference persists in `localStorage`.

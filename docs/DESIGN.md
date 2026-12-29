# Design notes

The screen is a bomb wired to a piece of lab equipment. Fixing the code cleans up the signal. Failing flattens it.

- **Show it, don't write it.** The home screen has a playable puzzle in place of instructions. Before adding text, check whether colour, motion or sound already says it.
- **Never leak a bluff.** Until the round ends, the scope, header, received value and Rubber Duck count look the same whether or not there is a bug.
- **Colour:** dark blue-grey background. Yellow is for the main action and rewards, green for fixed, red for broken. Each lab has its own colour in `js/config.js`.
- **State never relies on colour alone.** Lines also get "OK", "Bug" or "Fix", and the scope changes shape.
- **Type:** Orbitron for titles and scores, Chakra Petch for the interface, JetBrains Mono for code.
- **Phones first.** The code must be on screen when a puzzle opens at 375 × 667. Code lines are 44px tall and the main button stays in reach at the bottom.
- **Motion** follows the device's reduced-motion setting, and the footer has a switch. With motion off there are no pulses, sparks, flickers or vibration.
- **Keyboard:** every control works without a pointer, and focus moves to the next button after a puzzle.

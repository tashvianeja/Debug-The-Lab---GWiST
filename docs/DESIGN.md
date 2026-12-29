# Design notes

The lab is a tower standing on a circuit-board city. The power is out, and each topic is a floor. Clearing a floor turns its lights and machine back on and sends the lift up.

- **One world.** The title screen and the map are the same tower seen from two distances. A puzzle happens in a room on that floor. A new screen should have a place in the building.
- **The bomb is an object.** The clock, example and fuse are parts of one cream lab instrument. A wire runs from it to every line of code, and tapping a line cuts its wire.
- **Show it, don't write it.** Before adding text, check whether colour, motion or sound already says it.
- **Never leak a bluff.** Until the round ends, the wires, lamps, received value and Rubber Duck count look the same whether or not there is a bug.
- **Colour:** teal night (`#0B2B36`), cream enamel (`#EAE5D3`) for objects you handle, and one flat colour per floor, set in `js/config.js`. Amber is the main action. Green, amber and red mean right first time, needed a second go, and missed.
- **State never relies on colour alone.** Lines also get "OK", "Bug" or "Fix", and cut wires have a gap.
- **Type:** Tektur for titles and scores, Chakra Petch for the interface, JetBrains Mono for code.
- **Drawings** are inline SVG in `js/art.js`. No emoji on screen. The only ones are the squares in the copied share text, because a chat message can't hold a drawing.
- **Avoid:** glowing neon on black, gradients as decoration, glass panels, rows of identical cards, small capital labels above headings.
- **Phones first.** Stacked layout in portrait, bomb beside the code in landscape. Code lines are 44px tall.
- **Motion** follows the device's reduced-motion setting, with a switch in Settings.
- **Browsers:** avoid the View Transitions API. It crashed the map in the WebKit build used for testing, so `glide()` animates the tower instead.

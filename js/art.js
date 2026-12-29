// Every drawing in the game, as inline SVG. Colours come from CSS classes, so a room can go dark or light up:
//   b = body, t = trim, g = glow, s = trim line, l = thin line
const ART = (() => {
  "use strict";
  const range = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join("");
  const reel = (x, y, r) => `<g class="spin" style="transform-origin:${x}px ${y}px"><circle class="t" cx="${x}" cy="${y}" r="${r}"/>${
    range(3, (i) => { const a = (i * 2 * Math.PI) / 3; return `<circle class="b" cx="${(x + Math.cos(a) * r * 0.52).toFixed(1)}" cy="${(y + Math.sin(a) * r * 0.52).toFixed(1)}" r="${r * 0.25}"/>`; })
  }<circle class="b" cx="${x}" cy="${y}" r="${r * 0.12}"/></g>`;

  // One working machine per floor, on a 240 x 110 stage that stands on y = 110.
  const MACHINES = {
    // A tape computer typing at its prompt.
    basics: `<rect class="b" x="8" y="14" width="92" height="96" rx="5"/>${reel(33, 40, 18)}${reel(75, 40, 18)}
      <path class="s" d="M33 58q21 16 42 0"/><rect class="t" x="20" y="76" width="68" height="5"/><g class="blink">${range(6, (i) => `<rect class="g" x="${20 + i * 12}" y="90" width="7" height="7" rx="1"/>`)}</g>
      <rect class="b" x="116" y="26" width="104" height="64" rx="6"/><rect class="screen" x="123" y="33" width="90" height="50" rx="3"/>
      <path class="s type" d="M131 44h38M131 54h58M131 64h26"/><path class="s" d="M131 73l5 3-5 3"/><rect class="g cursor" x="141" y="72" width="8" height="7"/>
      <path class="b" d="M150 90h36l8 20h-52z"/>`,
    // A chute with a flap that sends each ball left or right.
    conditions: `<path class="b" d="M104 0h32v24l-6 8h-20l-6-8z"/><path class="s" d="M120 32v14"/>
      <path class="b" d="M20 76h64v34H20zM156 76h64v34h-64z"/><path class="t" d="M30 86h44v6H30zM166 86h44v6h-44z"/>
      <path class="s" d="M52 58h34M154 58h34" /><path class="s" d="M52 58v18M188 58v18"/>
      <g class="flap"><path class="t" d="M86 50h68a4 4 0 0 1 0 8H86a4 4 0 0 1 0-8z"/></g><circle class="b" cx="120" cy="54" r="9"/><circle class="g" cx="120" cy="54" r="4"/>
      <circle class="g ball left" r="7"/><circle class="g ball right" r="7"/>`,
    // Parcels riding a belt that never ends, under a stamp.
    loops: `<rect class="b" x="14" y="66" width="212" height="32" rx="16"/><rect class="s belt" x="14" y="66" width="212" height="32" rx="16"/>
      ${range(5, (i) => { const x = 32 + i * 44; return `<g class="spin" style="transform-origin:${x}px 82px"><circle class="t" cx="${x}" cy="82" r="10"/><path class="l" d="M${x - 7} 82h14M${x} 75v14"/></g>`; })}
      <path class="b" d="M40 98h10v12H40zM190 98h10v12h-10z"/><g class="parcels">${range(4, (i) => `<g transform="translate(${-52 + i * 68} 44)"><rect class="t" width="26" height="22" rx="2"/><path class="l" d="M13 0v22"/></g>`)}</g>
      <path class="b" d="M98 0h44v12H98z"/><g class="stamp"><path class="t" d="M115 8h10v18h-10z"/><rect class="g" x="104" y="26" width="32" height="8" rx="2"/></g>`,
    // Beads on strings, sliding between two posts.
    strings: `<path class="b" d="M12 12h12v98H12zM216 12h12v98h-12zM4 104h28v6H4zM208 104h28v6h-28z"/>
      <path class="s" d="M24 30h192M24 58h192M24 86h192"/>
      <g class="slide a">${range(4, (i) => `<rect class="t" x="${36 + i * 24}" y="20" width="20" height="20" rx="4"/>`)}<path class="l" d="M42 34l4-9 4 9M66 25h5a2 2 0 0 1 0 5h-5zM66 30h6a2 2 0 0 1 0 5h-6zM99 27a5 5 0 1 0 0 6M114 25v10h3a5 5 0 0 0 0-10z"/></g>
      <g class="slide b2">${range(3, (i) => `<circle class="g" cx="${120 + i * 26}" cy="58" r="11"/>`)}</g>
      <g class="slide c">${range(5, (i) => `<rect class="${i % 2 ? "g" : "t"}" x="${34 + i * 22}" y="76" width="18" height="20" rx="9"/>`)}</g>`,
    // Bars being sorted by a crane on a rail.
    algorithms: `<path class="b" d="M6 4h228v9H6z"/><path class="b" d="M10 13h8v97h-8zM222 13h8v97h-8z"/>
      <g class="crane"><path class="t" d="M22 10h28v10H22z"/><path class="s" d="M36 20v14"/><path class="s" d="M26 42v-8h20v8"/></g>
      ${[58, 26, 44, 18, 52, 34].map((h, i) => `<rect class="${i % 2 ? "g" : "t"} col s${i}" x="${30 + i * 32}" y="${110 - h}" width="22" height="${h}" rx="2"/>`).join("")}`,
    // A small network, and a ball settling at the bottom of the loss curve.
    ml: `<rect class="b" x="8" y="10" width="112" height="100" rx="6"/><g class="net"><path class="s" d="M28 34l36-10M28 34l36 26M28 34l36 60M28 60l36-36M28 60h36M28 60l36 34M28 86l36-62M28 86l36-26M28 86l36 8M64 24l38 36M64 60h38M64 94l38-34"/></g>
      ${[[28, 34], [28, 60], [28, 86], [64, 24], [64, 60], [64, 94], [102, 60]].map(([x, y], i) => `<circle class="${i > 5 ? "g" : "t"} node" style="animation-delay:${(i % 4) * 0.2}s" cx="${x}" cy="${y}" r="7"/>`).join("")}
      <path class="b" d="M132 26c10 62 32 72 50 72s40-10 50-72v84H132z"/><path class="s" d="M132 26c10 62 32 72 50 72s40-10 50-72"/><circle class="g roll" r="8"/>`,
    // The core that powers the tower.
    boss: `${[8, 190].map((x) => `<rect class="b" x="${x}" y="12" width="42" height="98" rx="4"/>${range(5, (i) => `<rect class="t" x="${x + 6}" y="${22 + i * 17}" width="20" height="5"/><circle class="g node" style="animation-delay:${i * 0.15}s" cx="${x + 34}" cy="${24.5 + i * 17}" r="3"/>`)}`).join("")}
      <path class="b" d="M88 96h64l10 14H78z"/><circle class="b" cx="120" cy="54" r="44"/><circle class="s ring" cx="120" cy="54" r="37"/><circle class="s ring back" cx="120" cy="54" r="28"/>
      <circle class="t core" cx="120" cy="54" r="19"/><path class="l bolt" d="M123 41l-10 14h7l-3 12 11-15h-7z"/><path class="s" d="M50 40h26M50 68h26M164 40h26M164 68h26"/>`,
  };
  const machine = (id) => `<svg class="machine m-${id}" viewBox="0 0 240 110" aria-hidden="true">${MACHINES[id]}</svg>`;

  // The technician. Her arms, face and hair react to what happens on the bench.
  const tech = `<svg class="tech" viewBox="0 0 56 92" aria-hidden="true">
    <ellipse class="shade" cx="28" cy="90" rx="18" ry="2"/>
    <g class="body"><path fill="#23495A" d="M20 62h7v26h-9zM29 62h7l2 26h-9z"/><path fill="#FF6B57" d="M15 85h12v5H13zM29 85h12l2 5H29z"/>
      <g class="arm left"><path d="M19 40l-7 20" stroke="#F4F1E3" stroke-width="7" stroke-linecap="round"/><circle cx="11" cy="63" r="3.6" fill="#A8683F"/></g>
      <path fill="#F4F1E3" d="M20 35h16q5 1 5 7l2 33H13l2-33q0-6 5-7z"/><path fill="#FFBE3D" d="M24 35h8l-4 13z"/><path fill="none" stroke="#B9C9C6" stroke-width="1.5" d="M28 48v27M33 60h5"/>
      <g class="arm right"><path d="M37 40l7 20" stroke="#F4F1E3" stroke-width="7" stroke-linecap="round"/><circle cx="45" cy="63" r="3.6" fill="#A8683F"/></g>
      <g class="head"><circle cx="40" cy="7" r="6.5" fill="#1E1420"/><path fill="#1E1420" d="M12 20a16 16 0 0 1 32 0v8H12z"/><path fill="#A8683F" d="M25 30h6v7h-6z"/><path fill="#B97747" d="M16 19q12 1 18-6 2 6 6 6v5a12 11 0 0 1-24 0z"/>
        <path fill="#7FE3F2" stroke="#123C49" stroke-width="1.8" d="M17 19h9.5v7H17zM30 19h9.5v7H30z"/><path stroke="#123C49" stroke-width="1.8" d="M26 22h4"/>
        <circle class="eye" cx="22.5" cy="22.8" r="1.5" fill="#123C49"/><circle class="eye" cx="34.5" cy="22.8" r="1.5" fill="#123C49"/>
        <path class="mouth happy" fill="none" stroke="#5B2C1C" stroke-width="1.6" stroke-linecap="round" d="M25 30q3 2.5 6 0"/><circle class="mouth oh" cx="28" cy="31" r="1.9" fill="#5B2C1C"/></g></g></svg>`;

  // The city is a circuit board: chips, capacitors, resistors and heatsinks for buildings.
  const chip = (x, w, h) => `<g transform="translate(${x} ${300 - h})"><path class="far2" d="M0 0h${w}v${h}H0z"/>${range(Math.floor(h / 16), (i) => `<path class="pin" d="M-7 ${8 + i * 16}h7v6h-7zM${w} ${8 + i * 16}h7v6h-7z"/>`)}${
    range(Math.floor((h - 24) / 22), (r) => range(Math.floor((w - 12) / 16), (c) => ((r * 7 + c * 5 + x) % 4 ? "" : `<rect class="win" style="animation-delay:${(r * 3 + c * 7 + x) % 11}s" x="${10 + c * 16}" y="${14 + r * 22}" width="7" height="9"/>`)))}</g>`;
  const cap = (x, w, h) => `<g transform="translate(${x} ${300 - h})"><path class="far" d="M0 8q0-8 8-8h${w - 16}q8 0 8 8v${h}H0z"/><path class="pin" d="M${w - 14} 8h6v${h}h-6z"/><path class="far2" d="M0 22h${w}v5H0z"/></g>`;
  const sink = (x, w, h) => `<g transform="translate(${x} ${300 - h})">${range(Math.floor(w / 12), (i) => `<path class="far" d="M${i * 12} 0h7v${h}h-7z"/>`)}<path class="far" d="M0 ${h - 24}h${w}v24H0z"/></g>`;
  const mast = (x, h) => `<g transform="translate(${x} ${300 - h})"><path class="thin" d="M0 0v${h}M-9 24h18M-6 12h12"/><circle class="beacon" r="3.5"/></g>`;
  const city = `<svg class="city" viewBox="0 0 1200 360" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
    ${cap(20, 54, 120)}${sink(96, 84, 78)}${mast(212, 190)}${cap(236, 40, 90)}${chip(300, 92, 164)}${cap(420, 60, 74)}${sink(500, 72, 112)}${chip(596, 64, 96)}${mast(690, 150)}${cap(712, 48, 132)}${chip(786, 108, 128)}${sink(920, 96, 88)}${mast(1040, 210)}${cap(1058, 58, 106)}${chip(1140, 80, 172)}
    <path class="ground" d="M0 300h1200v60H0z"/>
    <path class="trace" d="M0 318h210l14 14h300l14-14h662M0 344h520l12-12h340l12 12h316M120 300v18M340 300v32M640 300v18M840 300v18M1080 300v18"/>
    <path class="current" d="M0 318h210l14 14h300l14-14h662"/><path class="current two" d="M1200 344H884l-12-12H532l-12 12H0"/>
    ${[120, 340, 640, 840, 1080].map((x, i) => `<circle class="via" cx="${x}" cy="${i === 1 ? 332 : 318}" r="4.5"/>`).join("")}</svg>`;

  // The room behind the bench: pipes, a window on the city, a fan and cable runs.
  const wall = `<svg class="wall" viewBox="0 0 1200 700" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">
    <path class="w1" d="M0 40h1200v16H0zM0 72h1200v8H0z"/>${range(9, (i) => `<path class="w1" d="M${60 + i * 140} 32h14v56h-14z"/>`)}
    <path class="wire1" d="M150 80v170q0 24 24 24h180q24 0 24 24v402M1130 80v210M330 80v90M560 80v420q0 20-20 20h-90"/><path class="wire2" d="M150 80v170q0 24 24 24h180q24 0 24 24v402M560 80v420q0 20-20 20h-90"/>
    <g class="view" transform="translate(76 0)"><rect class="w1" x="820" y="120" width="230" height="190" rx="12"/><rect class="sky" x="832" y="132" width="206" height="166" rx="5"/><path class="hill" d="M832 298v-60h30v-34h38v50h24v-84h36v68h30v-34h26v26h22v68z"/><path class="lights" d="M842 250h6M874 222h6M886 240h6M934 190h6M946 210h6M934 232h6M1000 240h6"/><path class="w1" d="M930 132h8v166h-8z"/></g>
    <circle class="w1" cx="690" cy="196" r="66"/><circle class="hole" cx="690" cy="196" r="54"/><g class="spin" style="transform-origin:690px 196px">${range(4, (i) => `<path class="w1" transform="rotate(${i * 90} 690 196)" d="M690 196c-22-14-22-40 0-50 16 14 14 34 0 50z"/>`)}</g>
    <path class="w1" d="M60 330h52v78H60z"/><circle class="hole" cx="86" cy="356" r="14"/><path class="needle" d="M86 356l8-9"/><path class="hole" d="M70 384h32v6H70zM70 395h32v6H70z"/>
    ${range(5, (i) => `<path class="w1" d="M${470 + i * 14} 560h7v90h-7z"/>`)}</svg>`;

  // Seven-segment digits for the bomb clock.
  const SEG = { a: "M3.5 1.5h5", b: "M10.5 3.5v5", c: "M10.5 11.5v5", d: "M3.5 18.5h5", e: "M1.5 11.5v5", f: "M1.5 3.5v5", g: "M3.5 10h5" };
  const LIT = ["abcdef", "bc", "abged", "abgcd", "fgbc", "afgcd", "afgedc", "abc", "abcdefg", "abcfgd"];
  const digits = (text) => [...text].map((c) => (c === ":" ? '<svg viewBox="0 0 4 20"><circle class="on" cx="2" cy="6.5" r="1.5"/><circle class="on" cx="2" cy="13.5" r="1.5"/></svg>'
    : `<svg viewBox="0 0 12 20">${Object.entries(SEG).map(([k, d]) => `<path class="${LIT[c].includes(k) ? "on" : ""}" d="${d}"/>`).join("")}</svg>`)).join("");

  // Interface icons on a 24 x 24 grid.
  const I = {
    log: "M4 6l6 6-6 6M12 18h8", test: "M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.4 2h12.2a1.5 1.5 0 0 0 1.4-2L14 9V3M7.5 15h9",
    duck: "M13 11a4.5 4.5 0 1 0-4-4.5H5l2 3.5h2.5c0 2-1.5 2-3.5 2H3c0 5 3 8 8 8h2c5 0 8-3 8-8-2.5 1.5-5 1-8-1zM12.5 6.5h.01",
    ship: "M12 3c4 3 5 7 4 12H8C7 10 8 6 12 3zM8 11l-4 4v3l4-2M16 11l4 4v3l-4-2M10 18l2 3 2-3M12 9h.01",
    soundOn: "M11 5 6 9H3v6h3l5 4zM15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12", soundOff: "M11 5 6 9H3v6h3l5 4zM16 9l5 6M21 9l-5 6",
    settings: "M4 7h9M19 7h1M4 17h1M11 17h9M16 4.5v5M8 14.5v5", badges: "M7 3h10v6a5 5 0 0 1-10 0zM7 5H4v1a4 4 0 0 0 3.5 4M17 5h3v1a4 4 0 0 1-3.5 4M12 14v4M8 21h8l-1-3H9z",
    close: "M6 6l12 12M18 6L6 18", back: "M14 5l-7 7 7 7", lock: "M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3",
    cut: "M8.5 8.5L20 18M8.5 15.5L20 6M6 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6z", star: "M12 3l2.7 5.8 6.3.700-4.7 4.3 1.3 6.2-5.6-3.2L6.4 20l1.3-6.2L3 9.5l6.3-.7z",
    chain: "M9 15l6-6M10 6l2-2a4.2 4.2 0 0 1 6 6l-2 2M14 18l-2 2a4.2 4.2 0 0 1-6-6l2-2", heart: "M12 20l-7.5-7.5a4.6 4.6 0 0 1 6.5-6.5l1 1 1-1a4.6 4.6 0 0 1 6.5 6.5z",
    calendar: "M4 6h16v14H4zM4 10h16M8 3v5M16 3v5M9 15l2 2 4-4", bolt: "M13 3L5 14h6l-1 7 9-12h-6z", clock: "M12 21a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17zM12 8v5l3 2M9 2h6",
    tower: "M7 21V8l5-5 5 5v13zM4 21h16M10 11h4M10 15h4", wrench: "M15 4a5 5 0 0 0-5 6.5L4 16.5 7.5 20l6-6A5 5 0 0 0 20 9l-3 2-3-1-1-3z",
  };
  const icon = (id, cls = "") => `<svg class="ico ${cls}" viewBox="0 0 24 24" aria-hidden="true"><path d="${I[id]}"/></svg>`;

  return { machine, tech, city, wall, digits, icon };
})();

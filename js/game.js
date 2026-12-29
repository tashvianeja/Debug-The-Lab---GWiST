(() => {
  "use strict";

  const $ = (id) => document.getElementById(id);
  const SAVE_KEY = "gwist_debug_the_lab_v6";
  const LABS = CONFIG.labs;
  const { icon } = ART;
  const labById = (id) => LABS.find((l) => l.id === id);
  const byId = new Map();
  for (const lab of LABS) for (const p of [...PUZZLES[lab.id], ...CLEAN[lab.id]]) byId.set(p.id, { ...p, lab });

  /* ---------- Saved progress ---------- */

  // sets: stars for each puzzle set, by lab. daily: today's finished sprint. parked: a daily sprint left half done.
  const fresh = () => ({
    sets: {}, solved: [], seen: [], run: null, parked: null, daily: null, survival: { rounds: 0, score: 0 },
    stats: { ships: 0, ducks: 0, days: 0, lastDay: "" }, badges: [], muted: false, calm: null,
  });
  let save = fresh();
  const count = (n) => (Number.isSafeInteger(n) && n > 0 ? n : 0);
  const KINDS = ["clean", "ok", "miss"];
  const goodResults = (a) => Array.isArray(a) && a.every((r) => r && byId.has(r.id) && KINDS.includes(r.kind));

  function validRun(r) {
    return Boolean(r) && ["daily", "survival", "lab", "retry"].includes(r.mode)
      && Array.isArray(r.ids) && r.ids.length > 0 && r.ids.every((id) => byId.has(id))
      && goodResults(r.results) && Number.isInteger(r.i) && r.i >= 0 && r.i < r.ids.length
      && r.cur && Array.isArray(r.cur.found) && Array.isArray(r.cur.wrong) && Array.isArray(r.cur.cleared)
      && Array.isArray(r.cur.used) && Number.isFinite(r.cur.ms) && Number.isFinite(r.ms) && Boolean(r.charges)
      && (r.mode !== "lab" || (Boolean(labById(r.lab)) && r.set >= 0 && r.set < labById(r.lab).sets)) && (r.mode !== "survival" || r.hearts >= 0);
  }

  function load() {
    try {
      const d = JSON.parse(localStorage.getItem(SAVE_KEY));
      if (!d || typeof d !== "object") return;
      const ids = (a) => (Array.isArray(a) ? a.filter((id) => byId.has(id)) : []);
      save.solved = [...new Set(ids(d.solved))];
      save.seen = ids(d.seen);
      save.survival = { rounds: count(d.survival?.rounds), score: count(d.survival?.score) };
      save.muted = d.muted === true;
      save.calm = typeof d.calm === "boolean" ? d.calm : null;
      for (const lab of LABS) {
        const s = Array.isArray(d.sets?.[lab.id]) ? d.sets[lab.id] : d.labs?.[lab.id] ? [d.labs[lab.id].stars] : [];
        save.sets[lab.id] = s.slice(0, lab.sets).map((n) => Math.min(3, count(n)));
      }
      for (const k of ["ships", "ducks", "days"]) save.stats[k] = count(d.stats?.[k]);
      if (typeof d.stats?.lastDay === "string") save.stats.lastDay = d.stats.lastDay;
      save.badges = Array.isArray(d.badges) ? BADGES.map((b) => b.id).filter((id) => d.badges.includes(id)) : [];
      if (validRun(d.run)) save.run = d.run;
      if (validRun(d.parked)) save.parked = d.parked;
      if (typeof d.daily?.date === "string" && goodResults(d.daily.results)) {
        save.daily = { mode: "daily", date: d.daily.date, results: d.daily.results, ms: count(d.daily.ms), score: count(d.daily.score) };
      }
    } catch (_) { save = fresh(); }
  }

  function store() {
    try { localStorage.setItem(SAVE_KEY, JSON.stringify(save)); } catch (_) { /* private mode: play on without saving */ }
  }

  /* ---------- Progress up the tower ---------- */

  const starsOf = (lab, k) => save.sets[lab.id]?.[k] || 0;
  const powered = (lab) => Array.from({ length: lab.sets }, (_, k) => starsOf(lab, k)).every(Boolean);
  const reached = (lab) => LABS.slice(0, LABS.indexOf(lab)).every(powered);
  const isOpen = (lab, k) => reached(lab) && (k === 0 || starsOf(lab, k - 1) > 0);
  // The first set without a star is where the technician stands. Null once the whole tower is lit.
  function nextStop() {
    for (const lab of LABS) for (let k = 0; k < lab.sets; k += 1) if (!starsOf(lab, k)) return { lab, k };
    return null;
  }
  const totalStars = () => LABS.reduce((sum, lab) => sum + (save.sets[lab.id] || []).reduce((a, b) => a + b, 0), 0);

  /* ---------- Badges ---------- */

  // Each badge has a goal and a way to read how far you are.
  const BADGES = [
    { id: "cut", icon: "cut", name: "First cut", how: "Defuse a bomb", at: () => save.solved.length, goal: 1 },
    { id: "clean", icon: "star", name: "Spotless", how: "Get 3 stars on a set", at: () => Math.max(0, ...Object.values(save.sets).flat()), goal: 3 },
    { id: "chain", icon: "chain", name: "On a roll", how: "Defuse 10 in a row", at: () => save.run?.streak || 0, goal: 10 },
    { id: "ship", icon: "ship", name: "Good nerves", how: "Ship 10 clean snippets", at: () => save.stats.ships, goal: 10 },
    { id: "fast", icon: "bolt", name: "Fast hands", how: "Defuse within 5 seconds", at: () => 0, goal: 1 },
    { id: "close", icon: "clock", name: "Too close", how: "Defuse with 3 seconds left", at: () => 0, goal: 1 },
    { id: "duck", icon: "duck", name: "Duck whisperer", how: "Ask the duck 10 times", at: () => save.stats.ducks, goal: 10 },
    { id: "days", icon: "calendar", name: "Regular", how: "Play 3 daily sprints in a row", at: () => save.stats.days, goal: 3 },
    { id: "week", icon: "log", name: "Full week", how: "Play 7 daily sprints in a row", at: () => save.stats.days, goal: 7 },
    { id: "night", icon: "heart", name: "Night shift", how: "Survive 15 rounds", at: () => save.survival.rounds, goal: 15 },
    { id: "hundred", icon: "wrench", name: "Hundred up", how: "Solve 100 puzzles", at: () => save.solved.length, goal: 100 },
    { id: "tower", icon: "tower", name: "Lights on", how: "Power every floor", at: () => LABS.filter(powered).length, goal: LABS.length },
  ];
  function award(...ids) {
    const won = BADGES.filter((b) => !save.badges.includes(b.id) && (ids.includes(b.id) || b.at() >= b.goal));
    if (!won.length) return;
    save.badges.push(...won.map((b) => b.id));
    if (save.run) (save.run.won ||= []).push(...won.map((b) => b.id));
    toast(`Badge: ${won.map((b) => b.name).join(", ")}`);
  }
  const chipFor = (b, got = true) => `<span class="badge${got ? " got" : ""}">${icon(b.icon)}</span>`;

  /* ---------- Wires: one from the bomb to every line of code ---------- */

  const WIRE_COLOURS = ["#FFBE3D", "#5CC8F2", "#EE92C6", "#F4F1E3", "#FF9B5E"];
  function drawWires() {
    const svg = $("wires");
    if (screen !== "game") return;
    const box = $("bench").getBoundingClientRect();
    const bomb = $("bomb").getBoundingClientRect();
    const rows = [...$("code").children];
    const sheet = $("sheet").getBoundingClientRect();
    const wide = sheet.left >= bomb.right; // side by side, or stacked on a phone
    const live = !answered();
    const parts = [];
    svg.setAttribute("viewBox", `0 0 ${box.width} ${box.height}`);
    if (live) rows.forEach((row, i) => {
      const at = row.getBoundingClientRect();
      const y = at.top - box.top + at.height / 2;
      const x = sheet.left - box.left;
      let d;
      if (wide) {
        const from = bomb.top - box.top + 36 + ((i + 0.5) * (bomb.height - 72)) / rows.length;
        const x0 = bomb.right - box.left - 4;
        const mid = (x0 + x) / 2;
        d = `M${x0} ${from.toFixed(1)}C${mid + 14} ${from.toFixed(1)} ${mid - 14} ${(y + 10).toFixed(1)} ${x + 3} ${y.toFixed(1)}`;
      } else {
        const x0 = 3 + ((rows.length - 1 - i) * 19) / Math.max(1, rows.length - 1);
        d = `M${x0.toFixed(1)} ${bomb.bottom - box.top - 6}V${(y - 8).toFixed(1)}Q${x0.toFixed(1)} ${y.toFixed(1)} ${(x0 + 8).toFixed(1)} ${y.toFixed(1)}H${x + 3}`;
      }
      const n = i + 1;
      const { cur } = save.run;
      const state = cur.found.includes(n) ? "cut safe" : cur.wrong.includes(n) ? "cut dead" : cur.cleared.includes(n) ? "dead" : "";
      parts.push(`<path class="back ${state}" pathLength="100" d="${d}"/><path class="${state}" data-wire="${n}" pathLength="100" stroke="${WIRE_COLOURS[i % 5]}" d="${d}"/>${
        state ? "" : `<path class="pulse" style="animation-delay:${-i * 0.7}s" pathLength="100" d="${d}"/>`}`);
    });
    svg.innerHTML = parts.join("");
  }
  // Snip in place so the cut animates, then let the next redraw settle it.
  function snip(n, cls) {
    const wire = $("wires").querySelector(`[data-wire="${n}"]`);
    if (!wire) return;
    wire.previousElementSibling.remove();
    if (wire.nextElementSibling?.classList.contains("pulse")) wire.nextElementSibling.remove();
    wire.classList.add("cut", cls);
    const mid = wire.getPointAtLength(wire.getTotalLength() / 2);
    const box = $("bench").getBoundingClientRect();
    burst(box.left + mid.x, box.top + mid.y, cls === "safe" ? "#5FDC93" : "#FFBE3D", 12);
  }

  /* ---------- Motion and sound ---------- */

  const osCalm = window.matchMedia("(prefers-reduced-motion: reduce)");
  const isCalm = () => (save.calm === null ? osCalm.matches : save.calm);

  let audio = null;
  function note(freq, at, dur, type = "square", vol = 0.035, slideTo = 0) {
    const t = audio.currentTime + at;
    const osc = audio.createOscillator();
    const gain = audio.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, t);
    if (slideTo) osc.frequency.exponentialRampToValueAtTime(slideTo, t + dur);
    gain.gain.setValueAtTime(vol, t);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    osc.connect(gain).connect(audio.destination);
    osc.start(t);
    osc.stop(t + dur);
  }

  function sound(kind, step = 0) {
    if (save.muted) return;
    try {
      audio = audio || new (window.AudioContext || window.webkitAudioContext)();
      if (audio.state === "suspended") audio.resume().catch(() => {});
      const up = 2 ** (Math.min(step, 8) / 12); // the solve jingle climbs with the streak
      if (kind === "solve") {
        note(180, 0, 0.09, "square", 0.05, 60);
        [523, 659, 784].forEach((f, i) => note(f * up, 0.07 + i * 0.07, 0.13));
      } else if (kind === "hit") {
        note(300, 0, 0.1, "square", 0.05, 120);
        note(587, 0.08, 0.12);
      } else if (kind === "wrong") note(170, 0, 0.18, "sawtooth", 0.035, 90);
      else if (kind === "tool") note(300, 0, 0.3, "triangle", 0.06, 1200);
      else if (kind === "ship") note(200, 0, 0.45, "sawtooth", 0.03, 900);
      else if (kind === "boom") {
        note(140, 0, 0.7, "sawtooth", 0.09, 30);
        note(90, 0.05, 0.9, "square", 0.07, 25);
      }
      else if (kind === "tick") note(900, 0, 0.04, "square", 0.015);
      else if (kind === "finish") [523, 659, 784, 1047].forEach((f, i) => note(f, i * 0.1, 0.2));
    } catch (_) { /* no audio on this device */ }
  }

  function replay(node, cls) {
    node.classList.remove(cls);
    void node.offsetWidth;
    node.classList.add(cls);
  }

  const centre = (node) => { const b = node.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; };
  function burst(x, y, color, bits = 16) {
    if (isCalm()) return;
    for (let i = 0; i < bits; i += 1) {
      const bit = document.createElement("i");
      bit.className = "bit";
      bit.style.background = i % 4 ? color : "#fff";
      bit.style.left = `${x}px`;
      bit.style.top = `${y}px`;
      document.body.appendChild(bit);
      const angle = (i / bits) * Math.PI * 2;
      const reach = 40 + Math.random() * 60;
      bit.animate([
        { transform: "translate(-50%, -50%)", opacity: 1 },
        { transform: `translate(${Math.cos(angle) * reach}px, ${Math.sin(angle) * reach + 30}px) rotate(200deg)`, opacity: 0 },
      ], { duration: 500 + Math.random() * 300, easing: "cubic-bezier(.15,.7,.4,1)" }).onfinish = () => bit.remove();
    }
  }

  function smoke(node) {
    if (isCalm()) return;
    const [x, y] = centre(node);
    const box = $("bench").getBoundingClientRect();
    for (let i = 0; i < 9; i += 1) {
      const puff = document.createElement("i");
      puff.className = "smoke";
      const size = 24 + Math.random() * 46;
      puff.style.cssText = `width:${size}px;height:${size}px;left:${x - box.left - size / 2 + (Math.random() - 0.5) * 90}px;top:${y - box.top - size / 2}px`;
      $("bench").appendChild(puff);
      puff.animate([{ opacity: 0.75, transform: "scale(.4)" }, { opacity: 0, transform: `translate(${(Math.random() - 0.5) * 80}px, ${-110 - Math.random() * 90}px) scale(1.7)` }],
        { duration: 1300 + Math.random() * 900, delay: i * 70, easing: "ease-out", fill: "backwards" }).onfinish = () => puff.remove();
    }
  }

  let toastTimer = 0;
  function toast(text) {
    $("toast").textContent = text;
    $("toast").classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => $("toast").classList.remove("show"), 2400);
  }

  /* ---------- Screens ---------- */

  let screen = "";
  function show(name, focusEl) {
    screen = name;
    const main = name === "title" || name === "map" ? "home" : name;
    for (const s of ["home", "game", "result"]) $(s).hidden = s !== main;
    if (main === "home") $("home").className = name;
    document.body.classList.remove("boom");
    window.scrollTo(0, 0);
    if (focusEl) focusEl.focus({ preventScroll: true });
    roam();
  }
  // Move the camera between the title and the map: measure the tower, change the screen, then animate from the old size.
  function glide(change) {
    const tower = $("tower");
    const a = tower.getBoundingClientRect();
    change();
    if (isCalm() || !tower.animate) return;
    const b = tower.getBoundingClientRect();
    tower.animate([
      { transformOrigin: "0 0", transform: `translate(${a.left - b.left}px, ${a.top - b.top}px) scale(${a.width / b.width}, ${a.height / b.height})` },
      { transformOrigin: "0 0", transform: "none" },
    ], { duration: 700, easing: "cubic-bezier(.6, 0, .2, 1)" });
  }

  const stars = (n) => `<span class="stars" role="img" aria-label="${n} of 3 stars">${[1, 2, 3].map((i) => icon("star", i <= n ? "on" : "")).join("")}</span>`;
  const clockText = (ms) => {
    const s = Math.max(0, Math.ceil(ms / 1000));
    return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  };
  // Green: right first time. Amber: needed a second go or a lifeline. Red: missed.
  const tiles = (results) => results.map((r) => `<i class="${r.kind}"></i>`).join("");
  const heart = (on, cls = "") => icon("heart", `heart${on ? " on" : ""} ${cls}`);

  /* ---------- The tower ---------- */

  const floorAt = (i) => $("floors").children[LABS.length - 1 - i];
  function renderTower() {
    const here = nextStop();
    $("floors").replaceChildren(...LABS.map((lab, i) => {
      const f = document.createElement("div");
      const open = reached(lab);
      f.className = `floor${powered(lab) ? " on" : ""}${open ? "" : " shut"}${here?.lab === lab ? " next" : ""}`;
      f.style.setProperty("--hue", lab.color);
      f.style.setProperty("--dim", lab.dark);
      f.innerHTML = `${ART.machine(lab.id)}<h2 class="plate">${lab.name}</h2><div class="doors"></div>`;
      f.onclick = () => { if (screen === "title") visit(i); };
      f.lastChild.append(...Array.from({ length: lab.sets }, (_, k) => {
        const b = document.createElement("button");
        const at = here?.lab === lab && here.k === k;
        const can = isOpen(lab, k);
        b.type = "button";
        b.className = `door${at ? " here" : ""}`;
        b.disabled = !can;
        b.setAttribute("aria-label", `${lab.name}, set ${k + 1}${can ? `, ${starsOf(lab, k)} of 3 stars` : ", locked"}`);
        b.innerHTML = can ? `${k + 1}${stars(starsOf(lab, k))}` : icon("lock");
        b.onclick = () => startSet(lab, k);
        return b;
      }));
      return f;
    }).reverse());
    ride(here ? LABS.indexOf(here.lab) : LABS.length - 1);
  }
  const ride = (i) => $("tower").style.setProperty("--at", i);

  // On the title screen the lift wanders between floors. Tap a floor to call it.
  let roamer = 0;
  function visit(i) {
    ride(i);
    replay(floorAt(i), "lit");
    sound("tick");
  }
  function roam() {
    clearInterval(roamer);
    if (screen !== "title" || isCalm()) return;
    roamer = setInterval(() => { if (!document.hidden) ride(Math.floor(Math.random() * LABS.length)); }, 4200);
  }

  const paused = () => (save.run && save.run.mode !== "daily" ? save.run : null);
  function goTitle(focus = true) {
    pauseTimer();
    store();
    renderTower();
    const run = paused();
    const here = nextStop();
    const lab = run?.mode === "lab" ? labById(run.lab) : here?.lab;
    const k = run?.mode === "lab" ? run.set : here?.k;
    $("playText").textContent = run?.mode === "lab" ? "Resume" : "Play";
    $("playWhere").textContent = lab && (run?.mode === "lab" || totalStars()) ? `${lab.name} ${k + 1}` : "";
    const done = save.daily?.date === today() ? save.daily.results : dailyInProgress()?.results || [];
    $("dailyTiles").innerHTML = tiles(done) + "<i></i>".repeat(Math.max(0, CONFIG.dailyRounds - done.length));
    $("survivalHearts").innerHTML = Array.from({ length: CONFIG.hearts }, (_, i) => heart(i < (run?.mode === "survival" ? run.hearts : CONFIG.hearts))).join("")
      + (save.survival.rounds ? `<small>Best ${save.survival.rounds}</small>` : "");
    $("survivalText").textContent = run?.mode === "survival" ? "Resume survival" : "Survival";
    show("title", focus ? $("btnPlay") : null);
  }

  // from: the floor the lift was on before the last set, so it can ride up.
  function goMap(from) {
    pauseTimer();
    store();
    const n = save.solved.length;
    const at = CONFIG.ranks.findLastIndex(([min]) => n >= min);
    const to = CONFIG.ranks[at + 1]?.[0];
    $("rankName").textContent = CONFIG.ranks[at][1];
    $("rankFill").style.transform = `scaleX(${to ? (n - CONFIG.ranks[at][0]) / (to - CONFIG.ranks[at][0]) : 1})`;
    $("starCount").innerHTML = `${icon("star")}${totalStars()}<span class="sr-only"> stars</span>`;
    renderTower();
    show("map");
    const stop = nextStop();
    const target = stop ? LABS.indexOf(stop.lab) : LABS.length - 1;
    const look = (i, smooth) => {
      const b = floorAt(i).getBoundingClientRect();
      window.scrollTo({ top: window.scrollY + b.top + b.height / 2 - window.innerHeight * 0.55, behavior: smooth && !isCalm() ? "smooth" : "auto" });
    };
    if (from >= 0 && from < target) {
      $("lift").style.transition = "none";
      ride(from);
      look(from);
      void $("lift").offsetWidth;
      $("lift").style.transition = "";
      replay(floorAt(from), "lit");
      sound("ship");
      setTimeout(() => { if (screen === "map") { ride(target); look(target, true); } }, isCalm() ? 0 : 900);
    } else look(target);
    ($("floors").querySelector(".door.here") || $("btnTitle")).focus({ preventScroll: true });
  }

  /* ---------- Runs ---------- */

  // Pick puzzles you haven't seen lately, from the buggy pool or the bluffs. Later sets use longer snippets.
  const bySize = (a, b) => a.lines.length - b.lines.length || a.lines.join("").length - b.lines.join("").length;
  function draw(labId, n, source = PUZZLES, part = 0, parts = 1) {
    const all = [...source[labId]].sort(bySize);
    const size = Math.max(n, Math.ceil(all.length / parts));
    const start = Math.min(all.length - size, Math.floor((part * all.length) / parts));
    const pool = all.slice(Math.max(0, start), start + size).map((p) => p.id);
    let left = shuffle(pool.filter((id) => !save.seen.includes(id)));
    if (left.length < n) {
      save.seen = save.seen.filter((id) => !pool.includes(id));
      left = [...left, ...shuffle(pool.filter((id) => !left.includes(id)))];
    }
    const picked = left.slice(0, n);
    save.seen.push(...picked);
    return picked;
  }

  function shuffle(list, random = Math.random) {
    const a = [...list];
    for (let i = a.length - 1; i > 0; i -= 1) {
      const j = Math.floor(random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  const blank = () => ({ found: [], wrong: [], cleared: [], used: [], ms: 0 });

  function begin(mode, ids, extra = {}) {
    if (save.run?.mode === "daily" && mode !== "daily") save.parked = save.run;
    const n = 1;
    save.run = {
      mode, ids, i: 0, score: 0, streak: 0, results: [], ms: 0, cur: blank(),
      before: save.solved.length, charges: { log: n, test: n, duck: n }, ...extra,
    };
    renderPuzzle();
  }

  function startSet(lab, k) {
    const n = CONFIG.roundsPerSet;
    const bluffs = Math.floor(Math.random() * 3);
    let ids = shuffle([...draw(lab.id, n - bluffs, PUZZLES, k, lab.sets), ...draw(lab.id, bluffs, CLEAN)]);
    // The very first round is a gentle one, and the last set on a floor ends with a boss.
    if (!save.solved.length && lab === LABS[0] && k === 0) ids = [CONFIG.firstPuzzle, ...ids.filter((id) => id !== CONFIG.firstPuzzle)].slice(0, n);
    if (k === lab.sets - 1 && lab.id !== "boss") ids[n - 1] = draw("boss", 1)[0];
    begin("lab", ids, { lab: lab.id, set: k });
  }
  function play() {
    if (paused()?.mode === "lab") return resume();
    glide(() => goMap());
  }

  // Daily sprint: the date seeds the draw, so everyone gets the same five on the same day.
  const today = () => dateText(new Date());
  function dateText(d) {
    return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map((n) => String(n).padStart(2, "0")).join("-");
  }
  function seeded(text) {
    let h = 2166136261;
    for (const c of text) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
    return () => {
      h = (h + 0x6D2B79F5) | 0;
      let t = Math.imul(h ^ (h >>> 15), 1 | h);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function dailyIds(date) {
    const random = seeded(`debug-the-lab ${date}`);
    const n = CONFIG.dailyRounds;
    const bluffs = random() < 0.5 ? 1 : 2;
    const isBluff = shuffle(Array.from({ length: n }, (_, i) => i < bluffs), random);
    return shuffle(LABS, random).slice(0, n).map((lab, i) => {
      const pool = (isBluff[i] ? CLEAN : PUZZLES)[lab.id];
      return pool[Math.floor(random() * pool.length)].id;
    });
  }
  const dailyInProgress = () => [save.run, save.parked].find((r) => r?.mode === "daily" && r.date === today());

  function openDaily() {
    const date = today();
    if (save.daily?.date === date) return showResult(save.daily, false);
    const run = dailyInProgress();
    if (!run) return begin("daily", dailyIds(date), { date });
    if (save.run !== run) { save.run = run; save.parked = null; }
    resume();
  }
  function resume() {
    if (answered()) advance(); else renderPuzzle();
  }

  // Survival: endless, with a boss every fifth round and harder labs as you go.
  function survivalPick(round) {
    const lab = round % 5 === 4 ? LABS[6] : LABS[Math.floor(Math.random() * Math.min(6, 2 + Math.floor(round / 2)))];
    return draw(lab.id, 1, Math.random() < CONFIG.bluffChance ? CLEAN : PUZZLES)[0];
  }
  const startSurvival = () => begin("survival", [survivalPick(0)], { hearts: CONFIG.hearts });

  /* ---------- Bomb timer ---------- */

  let ticker = 0;
  let startedAt = 0;
  let lastSecond = -1;
  const puzzle = () => byId.get(save.run.ids[save.run.i]);
  const isBoss = () => puzzle().lab.id === "boss";
  const answered = () => save.run.results.length > save.run.i;
  function limitMs() {
    const t = CONFIG.timer;
    const full = isBoss() ? t.bossSeconds : t.seconds;
    // Survival fuses get shorter every round, down to a floor.
    const cutBy = save.run.mode === "survival" ? save.run.i * t.survivalCut : 0;
    return 1000 * Math.max(full * t.survivalFloor, full - cutBy);
  }
  const spentMs = () => save.run.cur.ms + (startedAt ? Date.now() - startedAt : 0);
  const timeLeft = () => Math.max(0, 1 - spentMs() / limitMs());
  const speedBonus = () => Math.ceil(timeLeft() * CONFIG.scoring.speedBonus);

  function pauseTimer() {
    if (startedAt && save.run) save.run.cur.ms = spentMs();
    startedAt = 0;
    clearInterval(ticker);
  }

  function runTimer() {
    clearInterval(ticker);
    startedAt = Date.now();
    lastSecond = -1;
    ticker = setInterval(renderTimer, 100);
    renderTimer();
  }

  function renderTimer() {
    const left = timeLeft();
    const second = Math.ceil((left * limitMs()) / 1000);
    $("fuse").style.setProperty("--left", left);
    $("game").classList.toggle("urgent", second <= 10 && !answered());
    if (second !== lastSecond) {
      $("clock").innerHTML = ART.digits(clockText(second * 1000));
      $("clock").setAttribute("aria-label", `${second} seconds left`);
      if (startedAt && second > 0 && second <= 10 && lastSecond > 0) sound("tick");
      lastSecond = second;
    }
    if (startedAt && !left) explode("time");
  }

  document.addEventListener("visibilitychange", () => {
    if (screen === "game" && !answered()) {
      if (document.hidden) { pauseTimer(); store(); } else if (!coaching) runTimer();
    }
  });
  window.addEventListener("pagehide", () => {
    if (screen === "game" && !answered()) pauseTimer();
    store();
  });

  /* ---------- Puzzle screen ---------- */

  const KEYWORDS = new Set("def return for in while if elif else and or not True False None break continue is lambda import from".split(" "));
  const BUILTINS = new Set("range len sum round sorted enumerate zip list float int min max abs set dict str print".split(" "));
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  function highlight(line) {
    return line.replace(/(#.*$)|('[^']*'|"[^"]*")|(\b\d+(?:\.\d+)?\b)|([A-Za-z_]\w*)|([&<>"])/g, (tok, com, str, num, word) => {
      if (com) return `<span class="t-com">${esc(tok)}</span>`;
      if (str) return `<span class="t-str">${esc(tok)}</span>`;
      if (num) return `<span class="t-num">${tok}</span>`;
      if (KEYWORDS.has(word)) return `<span class="t-kw">${tok}</span>`;
      if (BUILTINS.has(word)) return `<span class="t-fn">${tok}</span>`;
      return esc(tok);
    });
  }

  const TOOLS = ["log", "test", "duck"];

  let coaching = false; // the first round ever waits for the player before the fuse is lit
  function renderPuzzle() {
    const run = save.run;
    const p = puzzle();
    const boss = isBoss();
    $("game").style.removeProperty("--wall");
    coaching = run.mode === "lab" && !save.solved.length && !run.results.length && !run.cur.ms;
    $("game").className = `${boss ? "boss" : ""} ${coaching ? "coach" : ""}`;
    $("game").style.setProperty("--hue", p.lab.color);
    $("game").style.setProperty("--dim", p.lab.dark);
    $("scene").className = "scene";
    $("scene").innerHTML = ART.machine(p.lab.id) + ART.tech;
    $("runSteps").hidden = run.mode === "survival";
    $("hearts").hidden = run.mode !== "survival";
    if (run.mode !== "survival") {
      $("runSteps").innerHTML = run.ids.map((_, i) => `<i class="${run.results[i]?.kind || (i === run.i ? "now" : "")}"></i>`).join("");
      $("runSteps").setAttribute("aria-label", `Round ${run.i + 1} of ${run.ids.length}`);
    }
    $("puzzleTitle").textContent = p.title;
    $("ioCall").innerHTML = highlight(p.input);
    $("ioWant").textContent = p.expected;
    $("ioGot").textContent = "?";
    $("io").className = "io";

    $("code").className = "code";
    $("code").replaceChildren(...p.lines.map((line, i) => {
      const n = i + 1;
      const b = document.createElement("button");
      b.type = "button";
      b.className = "line";
      b.dataset.line = n;
      b.innerHTML = `<span class="num">${n}</span><code>${highlight(line)}</code><span class="mark"></span>`;
      b.onclick = () => tapLine(n);
      if (run.cur.found.includes(n)) markLine(b, "hit", "Bug");
      if (run.cur.wrong.includes(n)) markLine(b, "fine", "OK");
      if (run.cur.cleared.includes(n)) markLine(b, "duck", "");
      return b;
    }));
    if (run.cur.used.includes("log")) showLog(p);
    if (run.cur.used.includes("test")) showTest(p);

    renderHud();
    renderScore();
    renderLamps();
    renderTools();
    $("say").hidden = true;
    $("tools").hidden = false;
    $("btnContinue").hidden = true;
    $("report").hidden = true;
    show("game");
    $("puzzleTitle").focus({ preventScroll: true });
    if (coaching) {
      speak("Tap the line that is wrong. If they are all fine, ship it.");
      lastSecond = -1;
      renderTimer();
    } else {
      if (boss) speak("This one has two bugs, or none.");
      runTimer();
    }
    drawWires();
    store();
  }

  function markLine(b, cls, text) {
    b.classList.add(cls);
    if (document.activeElement === b) {
      // Keep keyboard focus in the code when this line can no longer be picked.
      const rows = [...b.parentElement.children];
      const at = rows.indexOf(b);
      [...rows.slice(at + 1), ...rows.slice(0, at)].find((r) => !r.disabled)?.focus({ preventScroll: true });
    }
    b.disabled = true;
    b.querySelector(".mark").textContent = text;
  }

  function renderHealth() {
    const { hearts } = save.run;
    const lost = answered() && save.run.results.at(-1).kind === "miss";
    $("hearts").innerHTML = Array.from({ length: CONFIG.hearts }, (_, i) => heart(i < hearts, lost && i === hearts ? "lost" : "")).join("");
    $("hearts").setAttribute("aria-label", `Server health: ${hearts} of ${CONFIG.hearts}`);
  }

  const power = () => (save.run.streak >= 5 ? 3 : save.run.streak >= 3 ? 2 : 1);

  function renderHud() {
    const { streak } = save.run;
    if (save.run.mode === "survival") renderHealth();
    $("charge").innerHTML = [1, 2, 3, 4, 5].map((i) => `<i class="${i <= streak ? "on" : ""}"></i>`).join("");
    $("charge").setAttribute("aria-label", `Streak ${streak}, score times ${power()}`);
    $("power").textContent = power() > 1 ? `×${power()}` : "";
    $("game").classList.toggle("power2", power() > 1);
  }

  let shownScore = 0;
  function countTo(node, from, to) {
    if (isCalm() || from === to) { node.textContent = to; return; }
    const start = performance.now();
    const step = (now) => {
      const t = Math.min(1, (now - start) / 500);
      node.textContent = Math.round(from + (to - from) * (1 - (1 - t) ** 3));
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
  function renderScore() {
    countTo($("score"), shownScore, save.run.score);
    shownScore = save.run.score;
  }

  // Boss bombs have a lamp for each possible bug. The lamps look the same on a bluff.
  function renderLamps() {
    $("lamps").innerHTML = isBoss() ? [0, 1].map((i) => `<i class="${i < save.run.cur.found.length ? "ok" : ""}"></i>`).join("") : "";
  }

  const bugType = (p) => {
    const s = p.concept.replace(/^2 bugs: /, "");
    return s[0].toUpperCase() + s.slice(1);
  };

  function speak(text) {
    $("say").hidden = false;
    $("say").textContent = text;
  }

  const buzz = (ms) => { if (!isCalm()) navigator.vibrate?.(ms); };

  function tapLine(n) {
    const run = save.run;
    if (answered()) return;
    const p = puzzle();
    const cur = run.cur;
    if (cur.found.includes(n) || cur.wrong.includes(n)) return;
    const row = $("code").querySelector(`[data-line="${n}"]`);

    if (!p.bugLines.includes(n)) {
      const cost = CONFIG.timer.wrongTapSeconds;
      cur.wrong.push(n);
      if (!coaching) cur.ms += cost * 1000;
      run.streak = 0;
      markLine(row, "fine", "OK");
      replay(row, "shake");
      replay($("bomb"), "shake");
      snip(n, "dead");
      if (!coaching) pop(`−${cost}s`, true);
      $("live").textContent = `Line ${n} is fine.${coaching ? "" : ` ${cost} seconds lost`}`;
      if (coaching) speak("That line is fine. Compare the expected result with the loop.");
      else if (p.nearMiss?.[n]) speak(p.nearMiss[n]);
      buzz(60);
      renderHud();
      sound("wrong");
      store();
      renderTimer();
      return;
    }

    cur.found.push(n);
    renderLamps();
    snip(n, "safe");
    if (cur.found.length < p.bugLines.length) {
      markLine(row, "hit", "Bug");
      $("live").textContent = "One bug found, one left";
      buzz(30);
      sound("hit");
      store();
      return;
    }

    defuse();
  }

  function pop(text, bad = false) {
    $("pop").textContent = text;
    $("pop").classList.toggle("bad", bad);
    replay($("pop"), "go");
  }

  function ship() {
    if (answered()) return;
    if (puzzle().bugLines.length) explode("ship");
    else {
      sound("ship");
      save.stats.ships += 1;
      launch();
      defuse();
    }
  }

  // The snippet leaves for production.
  function launch() {
    if (isCalm()) return;
    const rocket = document.createElement("div");
    rocket.innerHTML = icon("ship");
    const [x, y] = centre($("btnShip"));
    rocket.style.cssText = `position:fixed;z-index:20;left:${x - 40}px;top:${y - 40}px;color:#5FDC93;pointer-events:none`;
    rocket.firstChild.style.cssText = "width:80px;height:80px;fill:#0C5030;stroke-width:1.5";
    document.body.appendChild(rocket);
    rocket.animate([{ transform: "none" }, { transform: "translateY(16px)", offset: 0.2 }, { transform: `translateY(${-y - 120}px)` }], { duration: 1000, easing: "cubic-bezier(.6,0,.9,.4)" }).onfinish = () => rocket.remove();
  }

  function defuse() {
    const { run } = save;
    const p = puzzle();
    pauseTimer();
    const s = CONFIG.scoring;
    run.streak += 1;
    const points = (s.base + (isBoss() ? s.bossBonus : 0) + speedBonus()) * power();
    run.score += points;
    if (!save.solved.includes(p.id)) save.solved.push(p.id);
    const left = (timeLeft() * limitMs()) / 1000;
    if (!coaching) award(...(run.cur.ms < 5000 ? ["fast"] : []), ...(left <= 3 ? ["close"] : []));
    burst(...centre($("clock")), p.lab.color, 20);
    $("scene").classList.add("on");
    $("game").style.setProperty("--wall", `color-mix(in oklab, ${p.lab.color} 38%, ${p.lab.dark})`);
    pop(`+${points}`);
    replay($("chargeBox"), "bump");
    if (run.streak === 3 || run.streak === 5) slam(`×${power()}`);
    buzz([20, 40, 20]);
    sound("solve", run.streak - 1);
    endRound(run.cur.wrong.length || run.cur.used.length ? "ok" : "clean", true);

    // Survival restocks the lifelines every few saves.
    if (run.mode === "survival" && run.results.filter((r) => r.kind !== "miss").length % CONFIG.restockEvery === 0) {
      for (const t of TOOLS) run.charges[t] = Math.min(3, run.charges[t] + 1);
      toast("Lifelines restocked");
      store();
    }
  }

  function explode(cause) {
    if (answered()) return;
    const { run } = save;
    pauseTimer();
    run.streak = 0;
    if (run.mode === "survival") run.hearts -= 1;
    slam("BOOM", true);
    replay(document.body, "boom");
    burst(...centre($("clock")), "#FF9B5E", 40);
    smoke($("clock"));
    $("game").style.setProperty("--wall", "#08222B");
    buzz([80, 40, 160]);
    sound("boom");
    endRound("miss", false, cause);
  }

  function slam(text, bad = false) {
    $("overText").textContent = text;
    $("overText").classList.toggle("bad", bad);
    replay($("overText"), "go");
  }

  function endRound(kind, saved, cause) {
    const { run } = save;
    const p = puzzle();
    run.ms += run.cur.ms;
    run.results.push({ id: p.id, kind });
    if (run.mode !== "survival") $("runSteps").children[run.i].className = kind;
    coaching = false;
    renderHud();
    renderScore();
    showPatch(p);
    $("game").classList.remove("urgent", "coach");
    $("game").classList.add("answered", saved ? "saved" : "lost");
    $("puzzleTitle").textContent = p.bugLines.length ? bugType(p) : "No bug in this one";
    $("tools").hidden = true;
    $("say").hidden = true;

    $("report").hidden = false;
    $("reportWhy").textContent = p.explanation;
    $("reportTitle").textContent = `Incident ${saved ? "prevented" : "caused"}`;
    $("reportText").textContent = p.incident;
    $("live").textContent = saved ? "Defused" : cause === "ship" ? "Boom. You shipped a bug" : "Boom. Out of time";

    const over = run.mode === "survival" ? run.hearts <= 0 : run.i + 1 >= run.ids.length;
    $("btnContinue").hidden = false;
    $("btnContinue").textContent = over ? "Finish" : "Next";
    $("btnContinue").focus({ preventScroll: true });
    drawWires();
    award();
    store();
  }

  // Replace the code with a diff: the buggy lines struck out, the fix underneath.
  function showPatch(p) {
    const rows = [];
    p.lines.forEach((line, i) => {
      const swap = p.patch[i + 1];
      if (swap === undefined) return rows.push(["", i + 1, line]);
      const next = swap.split("\n").filter((l) => l.trim());
      if (!next.includes(line)) rows.push(["cut", i + 1, line]);
      next.forEach((l) => rows.push(l === line ? ["", i + 1, l] : ["add", "+", l]));
    });
    $("code").className = "code running";
    $("code").innerHTML = rows.map(([cls, n, line], i) =>
      `<div class="line ${cls}" style="--n:${i}"><span class="num">${n}</span><code>${highlight(line)}</code>${
        cls ? `<span class="mark">${cls === "cut" ? "Bug" : "Fix"}</span>` : ""}</div>`).join("");
    // Keep the fix above the sticky button on phones.
    $("code").querySelector(".cut, .add")?.scrollIntoView({ block: "nearest", behavior: isCalm() ? "auto" : "smooth" });
    $("ioGot").textContent = p.bugLines.length ? p.actual : p.expected;
    $("io").classList.add(p.bugLines.length ? "fail" : "pass");
  }

  /* ---------- Lifelines ---------- */

  function renderTools() {
    const { charges, cur } = save.run;
    for (const t of TOOLS) {
      const b = $(`tool-${t}`);
      b.disabled = !charges[t] || cur.used.includes(t);
      b.querySelector("b").textContent = charges[t];
    }
  }

  function useTool(tool) {
    const { run } = save;
    const p = puzzle();
    if (answered() || !run.charges[tool] || run.cur.used.includes(tool)) return;
    run.charges[tool] -= 1;
    if (tool === "duck") save.stats.ducks += 1;
    run.cur.used.push(tool);
    renderTools();
    sound("tool");
    if (tool === "log") {
      showLog(p);
      $("live").textContent = Object.entries(p.log).map(([n, text]) => `Line ${n}: ${text}`).join(". ");
    } else if (tool === "test") {
      showTest(p);
      replay($("io"), "bump");
      $("live").textContent = `Expected ${p.expected}, received ${p.actual}`;
    } else {
      // Dim half of the snippet. The count depends only on its length, so it can't expose a bluff.
      const safe = shuffle(p.lines.map((_, i) => i + 1).filter((n) => !p.bugLines.includes(n) && !run.cur.wrong.includes(n)));
      run.cur.cleared = safe.slice(0, Math.max(0, Math.floor(p.lines.length / 2) - run.cur.wrong.length));
      for (const n of run.cur.cleared) markLine($("code").querySelector(`[data-line="${n}"]`), "duck", "");
      $("live").textContent = `Safe lines: ${run.cur.cleared.join(", ")}`;
    }
    award();
    drawWires();
    store();
  }

  function showLog(p) {
    let step = 0;
    for (const row of $("code").children) {
      const text = p.log[row.dataset.line];
      if (!text) continue;
      const out = document.createElement("span");
      out.className = "log";
      out.textContent = text;
      out.style.animationDelay = `${step * 140}ms`;
      step += 1;
      row.appendChild(out);
    }
  }

  function showTest(p) {
    $("ioGot").textContent = p.actual;
    $("io").classList.add(p.actual === p.expected ? "pass" : "fail");
  }

  function advance() {
    if (!answered()) return;
    const { run } = save;
    if (run.mode === "survival" && run.hearts > 0) run.ids.push(survivalPick(run.results.length));
    if (run.i + 1 >= run.ids.length) return finishRun();
    run.i += 1;
    run.cur = blank();
    renderPuzzle();
  }

  /* ---------- Results ---------- */

  const tally = (run) => ({
    total: run.results.length,
    clean: run.results.filter((r) => r.kind === "clean").length,
    solved: run.results.filter((r) => r.kind !== "miss").length,
  });
  function starsFor({ total, clean, solved }) {
    const half = Math.ceil(total / 2);
    return clean === total ? 3 : solved >= total - 1 && clean >= half ? 2 : solved >= half ? 1 : 0;
  }

  function finishRun() {
    const { run } = save;
    const t = tally(run);
    let record = false;
    if (run.mode === "daily") {
      save.daily = { mode: "daily", date: run.date, results: run.results, ms: Math.round(run.ms), score: run.score };
    } else if (run.mode === "survival") {
      record = t.solved > save.survival.rounds;
      save.survival = { rounds: Math.max(save.survival.rounds, t.solved), score: Math.max(save.survival.score, run.score) };
    } else if (run.mode === "lab") {
      const lab = labById(run.lab);
      const old = starsOf(lab, run.set);
      const earned = starsFor(t);
      record = earned > old && old > 0;
      const row = (save.sets[run.lab] ||= []);
      while (row.length < run.set) row.push(0);
      row[run.set] = Math.max(old, earned);
    }
    if (run.mode === "daily") {
      const before = new Date();
      before.setDate(before.getDate() - 1);
      save.stats.days = save.stats.lastDay === dateText(before) ? save.stats.days + 1 : 1;
      save.stats.lastDay = run.date;
    }
    award();
    save.run = null;
    store();
    showResult(run, true, record);
  }

  function showResult(run, justPlayed, record = false) {
    const t = tally(run);
    const lab = run.mode === "lab";
    const daily = run.mode === "daily";
    const earned = lab ? starsFor(t) : 0;
    const hue = lab ? labById(run.lab) : LABS[daily ? 2 : 6];
    $("result").style.setProperty("--hue", hue.color);
    $("result").style.setProperty("--dim", hue.dark);
    $("result").className = t.solved ? "saved" : "lost";
    $("resultScene").className = `scene${t.solved ? " on" : ""}`;
    $("resultScene").innerHTML = ART.tech + ART.machine(hue.id);
    $("resultStars").hidden = !lab;
    $("resultStars").innerHTML = lab ? stars(earned) : "";
    $("resultTitle").textContent = run.mode === "survival" ? `Survived ${t.solved} ${t.solved === 1 ? "round" : "rounds"}`
      : t.solved === t.total ? "Prod is safe" : t.solved ? `${t.solved} of ${t.total} defused` : "Prod is down";
    $("resultRow").innerHTML = tiles(run.results.slice(-30));
    $("resultRow").setAttribute("aria-label", `${t.solved} of ${t.total} defused`);
    $("resultTime").hidden = !daily;
    $("resultTime").textContent = clockText(run.ms);
    if (justPlayed) countTo($("resultScore"), 0, run.score); else $("resultScore").textContent = run.score;
    $("resultRecord").hidden = !record || !run.score;
    const rankAt = (n) => CONFIG.ranks.findLast(([min]) => n >= min)[1];
    const before = justPlayed ? rankAt(run.before) : rankAt(save.solved.length);
    $("rankUp").hidden = before === rankAt(save.solved.length);
    $("rankUp").textContent = `Rank up: ${rankAt(save.solved.length)}`;

    const won = justPlayed ? BADGES.filter((b) => run.won?.includes(b.id)) : [];
    $("earned").innerHTML = won.map((b) => `<div>${chipFor(b)}${b.name}</div>`).join("")
      + (daily && save.stats.days > 1 ? `<div>${chipFor(BADGES.find((b) => b.id === "days"))}${save.stats.days} days in a row</div>` : "");

    const review = run.results.filter((r) => r.kind === "miss").slice(-6);
    $("review").hidden = !review.length;
    $("reviewList").replaceChildren(...review.map((r) => {
      const p = byId.get(r.id);
      const b = document.createElement("button");
      b.type = "button";
      b.className = "key";
      b.textContent = p.title;
      b.onclick = () => begin("retry", [r.id]);
      return b;
    }));

    const passed = lab && earned > 0;
    const from = lab ? LABS.findIndex((l) => l.id === run.lab) : -1;
    $("btnNext").hidden = !passed;
    $("btnNext").textContent = powered(hue) && lab ? "Go up" : "Continue";
    $("btnNext").onclick = () => goMap(from);
    $("btnAgain").hidden = daily; // one sprint a day
    $("btnAgain").className = passed ? "key" : "key key-go";
    $("btnAgain").onclick = () => (lab ? startSet(hue, run.set) : run.mode === "survival" ? startSurvival() : begin("retry", run.results.map((r) => r.id)));
    $("btnCopy").className = daily ? "key key-go" : "key";
    $("btnCopy").onclick = () => share(run, t);
    $("btnBack").hidden = passed;
    $("btnBack").textContent = lab ? "Map" : "Home";
    $("btnBack").onclick = () => (lab ? goMap() : goTitle());
    show("result", passed ? $("btnNext") : daily ? $("btnCopy") : $("btnAgain"));
    if (justPlayed && t.solved) sound("finish");
    if (justPlayed && t.clean === t.total) burst(...centre($("resultRow")), "#FFBE3D", 28);
  }

  function shareText(run, t) {
    const squares = run.results.map((r) => ({ clean: "🟩", ok: "🟨", miss: "🟥" })[r.kind]);
    const rows = [];
    while (squares.length) rows.push(squares.splice(0, 10).join(""));
    const name = { daily: `Daily ${run.date}`, survival: "Survival", retry: "Retry" }[run.mode] || labById(run.lab).name;
    const score = run.mode === "survival" ? `Survived ${t.solved}` : `${t.solved}/${t.total}`;
    const link = location.protocol.startsWith("http") ? `\n${location.origin}${location.pathname}` : "";
    return `Debug the Lab · ${name}\n${rows.join("\n")}\n${score} in ${clockText(run.ms)}${link}`;
  }

  async function share(run, t) {
    const text = shareText(run, t);
    if (navigator.share && matchMedia("(pointer: coarse)").matches) {
      try { await navigator.share({ text }); return; } catch (err) { if (err.name === "AbortError") return; }
    }
    let ok = false;
    try {
      await navigator.clipboard.writeText(text);
      ok = true;
    } catch (_) {
      const field = document.createElement("textarea");
      field.value = text;
      document.body.appendChild(field);
      field.select();
      ok = document.execCommand("copy");
      field.remove();
      $("btnCopy").focus();
    }
    toast(ok ? "Copied. Paste it anywhere" : "Could not copy on this device");
  }

  /* ---------- Dialogs and settings ---------- */

  function renderBadges() {
    $("badgeList").innerHTML = BADGES.map((b) => {
      const got = save.badges.includes(b.id);
      const at = Math.min(b.at(), b.goal);
      return `<li>${chipFor(b, got)}<strong>${b.name}</strong><small>${b.how}${!got && b.goal > 1 && at ? ` (${at} of ${b.goal})` : ""}</small></li>`;
    }).join("");
  }

  // Every time the game opens, offer today's sprint until it is done.
  function offerDaily() {
    if (screen !== "title" || save.daily?.date === today() || document.querySelector("dialog[open]")) return;
    const run = dailyInProgress();
    const done = run?.results || [];
    $("dailyPopTiles").innerHTML = tiles(done) + "<i></i>".repeat(CONFIG.dailyRounds - done.length);
    $("dailyTitle").textContent = run ? "Finish today's sprint" : "Today's sprint is ready";
    const kept = Math.round((new Date(`${today()}T00:00`) - new Date(`${save.stats.lastDay}T00:00`)) / 864e5) === 1;
    $("dailyText").textContent = kept && save.stats.days > 0
      ? `Five bombs, the same for everyone today. Keep your ${save.stats.days}-day streak going.` : "Five bombs, the same for everyone today.";
    $("btnDailyStart").textContent = run ? "Resume" : "Start";
    $("dailyDialog").showModal();
  }

  function syncSettings() {
    document.body.classList.toggle("calm", isCalm());
    $("setMotion").checked = !isCalm();
    $("setSound").checked = !save.muted;
    $("btnSound").setAttribute("aria-pressed", String(!save.muted));
    $("btnSound").setAttribute("aria-label", save.muted ? "Turn sound on" : "Turn sound off");
    $("btnSound").innerHTML = icon(save.muted ? "soundOff" : "soundOn");
    roam();
  }

  let resetTimer = 0;
  function disarmReset() {
    clearTimeout(resetTimer);
    $("btnReset").classList.remove("armed");
    $("btnReset").textContent = "Reset progress";
  }
  function reset() {
    if (!$("btnReset").classList.contains("armed")) {
      $("btnReset").classList.add("armed");
      $("btnReset").textContent = "Erase everything?";
      resetTimer = setTimeout(disarmReset, 3500);
      return;
    }
    disarmReset();
    pauseTimer();
    save = { ...fresh(), muted: save.muted, calm: save.calm };
    $("settingsDialog").close();
    goTitle();
    toast("Progress erased");
  }

  /* ---------- Controls ---------- */

  $("backdrop").innerHTML = ART.city;
  $("lift").innerHTML = ART.tech;
  $("room").innerHTML = ART.wall;
  $("peek").innerHTML = ART.tech;
  $("btnTitle").innerHTML = icon("back");
  $("btnExit").innerHTML = icon("close");
  for (const t of TOOLS) $(`tool-${t}`).insertAdjacentHTML("afterbegin", icon(t));
  $("btnShip").insertAdjacentHTML("afterbegin", icon("ship"));

  const leave = () => (save.run?.mode === "lab" ? goMap() : goTitle());
  $("btnPlay").onclick = play;
  $("btnTitle").onclick = () => glide(() => goTitle());
  $("btnExit").onclick = leave;
  $("btnDaily").onclick = openDaily;
  $("btnDailyStart").onclick = () => { $("dailyDialog").close(); openDaily(); };
  $("btnSurvival").onclick = () => (paused()?.mode === "survival" ? resume() : startSurvival());
  $("btnBadges").onclick = () => { renderBadges(); $("badgesDialog").showModal(); $("badgesTitle").focus(); $("badgesDialog").scrollTop = 0; };
  $("btnSettings").onclick = () => { disarmReset(); $("settingsDialog").showModal(); };
  for (const b of document.querySelectorAll("[data-close]")) b.onclick = () => b.closest("dialog").close();
  new ResizeObserver(() => drawWires()).observe($("bench"));
  new ResizeObserver(() => drawWires()).observe($("code"));
  for (const t of TOOLS) $(`tool-${t}`).onclick = () => useTool(t);
  $("btnShip").onclick = ship;
  $("btnContinue").onclick = advance;
  $("btnReset").onclick = reset;
  $("setMotion").onchange = () => { save.calm = !$("setMotion").checked; syncSettings(); store(); };
  $("setSound").onchange = () => { save.muted = !$("setSound").checked; syncSettings(); store(); sound("tool"); };
  $("btnSound").onclick = () => { save.muted = !save.muted; syncSettings(); store(); sound("tool"); };
  osCalm.addEventListener?.("change", syncSettings);

  document.addEventListener("keydown", (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || document.querySelector("dialog[open]")) return;
    if (e.key === "Escape" && screen !== "title") return screen === "map" ? $("btnTitle").click() : screen === "game" ? leave() : $("btnBack").onclick();
    if (screen !== "game" || answered()) return;
    if (/^[1-9]$/.test(e.key)) $("code").querySelector(`[data-line="${e.key}"]`)?.click();
    else if (e.key.toLowerCase() === "s") ship();
    else if ("ctd".includes(e.key.toLowerCase())) useTool({ c: "log", t: "test", d: "duck" }[e.key.toLowerCase()]);
    else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      const rows = [...$("code").querySelectorAll("button:not(:disabled)")];
      if (!rows.length) return;
      e.preventDefault();
      const at = rows.indexOf(document.activeElement);
      const step = e.key === "ArrowDown" ? 1 : -1;
      rows[at < 0 ? (step > 0 ? 0 : rows.length - 1) : (at + step + rows.length) % rows.length].focus();
    }
  });

  if (CONFIG.websiteUrl) {
    $("clubLink").href = CONFIG.websiteUrl;
    $("clubLink").hidden = false;
  }

  load();
  syncSettings();
  disarmReset();
  goTitle(false);
  // Opening scene: the whole tower is running, then the power goes out from the top floor down.
  const lights = isCalm() ? [] : [...$("floors").children].filter((f) => !f.classList.contains("on"));
  lights.forEach((f, i) => {
    f.classList.add("on");
    setTimeout(() => { f.classList.remove("on"); }, 700 + i * 110);
  });
  setTimeout(offerDaily, lights.length ? 1900 : 300);
})();

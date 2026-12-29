(() => {
  "use strict";

  const $ = (id) => document.getElementById(id);
  const SAVE_KEY = "gwist_debug_the_lab_v6";
  const LABS = CONFIG.labs;
  const labById = (id) => LABS.find((l) => l.id === id);
  const byId = new Map();
  for (const lab of LABS) for (const p of [...PUZZLES[lab.id], ...CLEAN[lab.id]]) byId.set(p.id, { ...p, lab });

  /* ---------- Saved progress ---------- */

  // daily: today's finished sprint. parked: a daily sprint left half done to play something else.
  const fresh = () => ({
    labs: {}, solved: [], seen: [], run: null, parked: null, daily: null,
    survival: { rounds: 0, score: 0 }, muted: false, calm: null,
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
      && (r.mode !== "lab" || Boolean(labById(r.lab))) && (r.mode !== "survival" || r.hearts >= 0);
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
        const s = d.labs?.[lab.id];
        if (s) save.labs[lab.id] = { stars: Math.min(3, count(s.stars)), best: count(s.best) };
      }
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

  /* ---------- Lab icons ---------- */
  // Line drawings on a 48 x 48 grid. The .flow path carries the moving pulse.
  const ICONS = {
    basics: '<rect x="5" y="8" width="38" height="32" rx="4"/><path class="flow" d="M13 18l7 6-7 6M25 31h10"/>',
    conditions: '<path class="flow" d="M4 24h12L28 10h8M16 24l12 14h8"/><circle cx="40" cy="10" r="4"/><circle cx="40" cy="38" r="4"/><circle cx="16" cy="24" r="4"/>',
    loops: '<path class="flow" d="M40 20A17 17 0 0 0 9 17M8 28a17 17 0 0 0 31 3"/><path d="M9 7v10h10M39 41V31H29"/>',
    strings: '<path class="flow" d="M15 24h5M28 24h5"/><path d="M8 14H3v20h5M40 14h5v20h-5"/><rect x="8" y="19" width="8" height="10"/><rect x="20" y="19" width="8" height="10"/><rect x="32" y="19" width="8" height="10"/>',
    algorithms: '<path class="flow" d="M24 12L13 23 7 35M13 23l6 12M24 12l11 11 6 12"/><circle cx="24" cy="9" r="4"/><circle cx="13" cy="23" r="4"/><circle cx="35" cy="23" r="4"/><circle cx="7" cy="38" r="4"/><circle cx="19" cy="38" r="4"/><circle cx="41" cy="38" r="4"/>',
    ml: '<path d="M6 5v37h37"/><path class="flow" d="M11 9c3 20 10 26 31 27"/><circle cx="13" cy="19" r="2"/><circle cx="20" cy="26" r="2"/><circle cx="30" cy="38" r="2"/><circle cx="38" cy="32" r="2"/>',
    boss: '<path d="M24 3l18 10.5v21L24 45 6 34.5v-21z"/><path class="flow" d="M27 11L16 26h8l-3 12 12-16h-8z"/>',
  };
  const icon = (id) => `<svg class="lab-icon" viewBox="0 0 48 48" aria-hidden="true">${ICONS[id]}</svg>`;

  /* ---------- Oscilloscope: noisy while the code has bugs, clean once it is fixed ---------- */

  function makeScope(canvas) {
    const ctx = canvas.getContext("2d");
    const scope = { faults: 1, flat: false, color: "#70C6FF", kick: 0, t: 0 };
    let frame = 0;
    let last = 0;

    function paint() {
      const ratio = Math.min(2, window.devicePixelRatio || 1);
      const w = canvas.clientWidth;
      const h = canvas.clientHeight;
      if (!w) return;
      if (canvas.width !== Math.round(w * ratio)) canvas.width = Math.round(w * ratio);
      if (canvas.height !== Math.round(h * ratio)) canvas.height = Math.round(h * ratio);
      ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
      ctx.clearRect(0, 0, w, h);
      ctx.lineWidth = 2.5;
      ctx.lineJoin = "round";
      const centres = scope.faults === 2 ? [0.27, 0.73] : scope.faults === 1 ? [0.5] : [];
      const reach = scope.faults === 2 ? 0.13 : 0.18;
      const tick = Math.floor(scope.t * 14);
      let bad = null;
      let prev = null;
      for (let x = 0; x <= w; x += 3) {
        const u = x / w;
        const near = Math.max(0, ...centres.map((c) => 1 - Math.abs(u - c) / reach));
        const jitter = Math.sin(x * 12.9898 + tick * 78.233) * 43758.5453;
        const noise = scope.flat ? 0 : (jitter - Math.floor(jitter) - 0.5) * (near ? 0.35 + near * 0.55 : 0);
        const wave = scope.flat ? 0 : Math.sin(u * Math.PI * 4 - scope.t * 3) * 0.26 * (1 + scope.kick);
        const y = h * Math.min(0.96, Math.max(0.04, 0.5 + wave * (near ? 0.4 : 1) + noise));
        const isBad = near > 0;
        if (isBad !== bad) {
          if (prev) ctx.stroke();
          ctx.beginPath();
          ctx.strokeStyle = isBad || scope.flat ? "#FF7C8B" : scope.faults ? scope.color : "#4ADE94";
          if (prev) ctx.moveTo(...prev);
          bad = isBad;
        }
        ctx.lineTo(x, y);
        prev = [x, y];
      }
      ctx.stroke();
    }

    function loop(now) {
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      scope.t += dt;
      scope.kick *= 0.94;
      paint();
      frame = requestAnimationFrame(loop);
    }

    scope.set = (faults, color, flat = false) => {
      scope.flat = flat;
      if (faults < scope.faults) scope.kick = 0.8;
      scope.faults = faults;
      if (color) scope.color = color;
      if (!frame) paint();
    };
    scope.run = (on) => {
      cancelAnimationFrame(frame);
      frame = 0;
      if (on && !isCalm()) { last = performance.now(); frame = requestAnimationFrame(loop); } else if (on) { scope.kick = 0; paint(); }
    };
    return scope;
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
      if (audio.state === "suspended") audio.resume();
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

  function burst(node, color, bits = 16) {
    if (isCalm()) return;
    const box = node.getBoundingClientRect();
    for (let i = 0; i < bits; i += 1) {
      const bit = document.createElement("i");
      bit.className = "bit";
      bit.style.background = i % 4 ? color : "#fff";
      bit.style.left = `${box.left + box.width / 2}px`;
      bit.style.top = `${box.top + box.height / 2}px`;
      document.body.appendChild(bit);
      const angle = (i / bits) * Math.PI * 2;
      const reach = 40 + Math.random() * 60;
      bit.animate([
        { transform: "translate(-50%, -50%)", opacity: 1 },
        { transform: `translate(${Math.cos(angle) * reach}px, ${Math.sin(angle) * reach + 30}px) rotate(200deg)`, opacity: 0 },
      ], { duration: 500 + Math.random() * 300, easing: "cubic-bezier(.15,.7,.4,1)" }).onfinish = () => bit.remove();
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

  const demoScope = makeScope($("demoScope"));
  const gameScope = makeScope($("scope"));
  let screen = "";
  function show(name, focusEl) {
    screen = name;
    if (name === "home") document.body.classList.remove("overdrive");
    clearInterval(glitchTimer);
    for (const s of ["home", "game", "result"]) $(s).hidden = s !== name;
    window.scrollTo(0, 0);
    if (focusEl) focusEl.focus({ preventScroll: true });
    syncScopes();
  }

  const stars = (n) => `<span class="stars" role="img" aria-label="${n} of 3 stars">${
    [1, 2, 3].map((i) => `<svg viewBox="0 0 10 10" class="${i <= n ? "on" : ""}" aria-hidden="true"><path d="M5 .6 6.4 3.6 9.6 4 7.2 6.2 7.9 9.4 5 7.8 2.1 9.4 2.8 6.2 .4 4 3.6 3.6z"/></svg>`).join("")
  }</span>`;

  let justLit = null; // lab that just earned its first star

  const clockText = (ms) => {
    const s = Math.max(0, Math.ceil(ms / 1000));
    return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  };
  const tiles = (results, plain) => results.map((r) => `<i class="${plain && r.kind === "ok" ? "clean" : r.kind}"></i>`).join("");
  const heart = (on) => `<svg class="heart${on ? " on" : ""}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21 3.5 12.3a5.5 5.5 0 0 1 7.800-7.800l.7.8.7-.8a5.5 5.5 0 0 1 7.800 7.800z"/></svg>`;

  function goHome(focus = true) {
    pauseTimer();
    store();
    const n = save.solved.length;
    const at = CONFIG.ranks.findLastIndex(([min]) => n >= min);
    const [from, rank] = CONFIG.ranks[at];
    const to = CONFIG.ranks[at + 1]?.[0];
    $("rankName").textContent = rank;
    $("rankFill").style.transform = `scaleX(${to ? (n - from) / (to - from) : 1})`;

    const done = save.daily?.date === today() ? save.daily.results : dailyInProgress()?.results || [];
    $("dailyTiles").innerHTML = tiles(done, true) + "<i></i>".repeat(Math.max(0, CONFIG.dailyRounds - done.length));
    $("survivalHearts").innerHTML = heart(true).repeat(CONFIG.hearts);
    $("survivalBest").hidden = !save.survival.rounds;
    $("survivalBest").textContent = `Best ${save.survival.rounds}`;
    const paused = save.run && save.run.mode !== "daily";
    $("btnResume").hidden = !paused;

    $("labMap").replaceChildren(...LABS.map((lab) => {
      const rec = save.labs[lab.id];
      const b = document.createElement("button");
      b.type = "button";
      b.className = `lab${lab.id === "boss" ? " lab-boss" : ""}${rec?.stars ? " powered" : ""}${justLit === lab.id ? " lit" : ""}`;
      b.style.setProperty("--hue", lab.color);
      b.innerHTML = `${icon(lab.id)}<strong>${lab.name}</strong>${stars(rec?.stars || 0)}`;
      b.onclick = () => startLab(lab.id);
      return b;
    }));
    justLit = null;
    show("home", focus ? (paused ? $("btnResume") : $("btnDaily")) : null);
  }

  /* ---------- Runs ---------- */

  // Pick puzzles you haven't seen lately, from the buggy pool or the bluffs.
  function draw(labId, n, source = PUZZLES) {
    const pool = source[labId].map((p) => p.id);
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
    const n = mode === "lab" ? CONFIG.lifelinesPerLab : 1;
    save.run = {
      mode, ids, i: 0, score: 0, streak: 0, results: [], ms: 0, cur: blank(),
      before: save.solved.length, charges: { log: n, test: n, duck: n }, ...extra,
    };
    renderPuzzle();
  }

  function startLab(id) {
    const bluffs = Math.random() < 0.5 ? 1 : 2;
    begin("lab", shuffle([...draw(id, CONFIG.puzzlesPerLab - bluffs), ...draw(id, bluffs, CLEAN)]), { lab: id });
  }

  // Daily sprint: the date seeds the draw, so everyone gets the same five on the same day.
  function today() {
    const d = new Date();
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
      $("clock").textContent = clockText(second * 1000);
      if (startedAt && second > 0 && second <= 10 && lastSecond > 0) sound("tick");
      lastSecond = second;
    }
    if (startedAt && !left) explode("time");
  }

  document.addEventListener("visibilitychange", () => {
    if (screen === "game" && !answered()) {
      if (document.hidden) { pauseTimer(); store(); } else runTimer();
    }
    syncScopes();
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

  function renderPuzzle() {
    const run = save.run;
    const p = puzzle();
    const boss = isBoss();
    $("game").className = boss ? "boss" : "";
    $("game").style.setProperty("--hue", p.lab.color);
    $("runSteps").hidden = run.mode === "survival";
    $("health").hidden = run.mode !== "survival";
    if (run.mode !== "survival") {
      $("runSteps").innerHTML = run.ids.map((_, i) => `<i class="${run.results[i]?.kind || (i === run.i ? "now" : "")}"></i>`).join("");
      $("runSteps").setAttribute("aria-label", `Round ${run.i + 1} of ${run.ids.length}`);
    }
    $("puzzleTitle").textContent = p.title;
    $("puzzleLab").innerHTML = `${icon(p.lab.id)}<span class="sr-only">${p.lab.name}</span>`;
    $("scopeBox").className = "scope-box";
    $("ioCall").innerHTML = highlight(p.input);
    $("ioWant").textContent = p.expected;
    $("ioGot").textContent = "?";
    $("io").className = "io";
    $("task").textContent = boss ? "Find 2 bugs, or ship it" : "Find the bug, or ship it";

    $("code").className = "code";
    $("code").replaceChildren(...p.lines.map((line, i) => {
      const n = i + 1;
      const b = document.createElement("button");
      b.type = "button";
      b.className = "line";
      b.dataset.line = n;
      b.style.animationDelay = `${i * 45}ms`;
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
    renderStatus();
    renderTools();
    $("say").hidden = true;
    $("tools").hidden = false;
    $("btnContinue").hidden = true;
    $("report").hidden = true;
    show("game");
    $("puzzleTitle").focus({ preventScroll: true });
    runTimer();
    syncGlitch();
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
    $("hearts").innerHTML = Array.from({ length: CONFIG.hearts }, (_, i) => heart(i < hearts)).join("");
    $("hearts").setAttribute("aria-label", `${hearts} of ${CONFIG.hearts} hearts left`);
  }

  const power = () => (save.run.streak >= 5 ? 3 : save.run.streak >= 3 ? 2 : 1);

  function renderHud() {
    const { streak } = save.run;
    if (save.run.mode === "survival") renderHealth();
    $("charge").innerHTML = [1, 2, 3, 4, 5].map((i) => `<i class="${i <= streak ? "on" : ""}"></i>`).join("");
    $("charge").setAttribute("aria-label", `Streak ${streak}, score times ${power()}`);
    $("power").textContent = `×${power()}`;
    document.body.classList.toggle("overdrive", screen !== "home" && power() > 1);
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

  // The scope stays equally noisy for bugs and bluffs, so it never gives the answer away.
  function renderStatus() {
    const total = isBoss() ? 2 : 1;
    const left = total - save.run.cur.found.length;
    $("status").hidden = !isBoss();
    $("status").innerHTML = Array.from({ length: total }, (_, i) => `<i class="${i < left ? "" : "ok"}"></i>`).join("");
    gameScope.set(left, puzzle().lab.color);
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
      cur.ms += cost * 1000;
      run.streak = 0;
      markLine(row, "fine", "OK");
      replay(row, "shake");
      replay($("scopeBox"), "shake");
      pop(`−${cost}s`, true);
      $("live").textContent = `Line ${n} is fine. ${cost} seconds lost`;
      if (p.nearMiss?.[n]) speak(p.nearMiss[n]);
      buzz(60);
      renderHud();
      sound("wrong");
      store();
      renderTimer();
      return;
    }

    cur.found.push(n);
    renderStatus();
    if (cur.found.length < p.bugLines.length) {
      markLine(row, "hit", "Bug");
      burst($("scopeBox"), p.lab.color);
      replay($("console"), "shake");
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
    else { sound("ship"); defuse(); }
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
    gameScope.set(0);
    burst($("scopeBox"), p.lab.color);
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
    gameScope.set(0, null, true);
    slam("BOOM", true);
    replay(document.body, "boom");
    burst($("scopeBox"), "#FF7C8B", 36);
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
    const buggy = p.bugLines.length > 0;
    run.ms += run.cur.ms;
    run.results.push({ id: p.id, kind });
    if (run.mode !== "survival") $("runSteps").children[run.i].className = kind;
    syncGlitch();
    renderHud();
    renderScore();
    showPatch(p);
    $("game").classList.remove("urgent");
    $("game").classList.add("answered", saved ? "saved" : "lost");
    $("task").textContent = buggy ? bugType(p) : "No bug in this one";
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
    $("code").innerHTML = rows.map(([cls, n, line]) =>
      `<div class="line ${cls}"><span class="num">${n}</span><code>${highlight(line)}</code>${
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
      replay($("console"), "scanning");
      for (const n of run.cur.cleared) markLine($("code").querySelector(`[data-line="${n}"]`), "duck", "");
      $("live").textContent = `Safe lines: ${run.cur.cleared.join(", ")}`;
    }
    store();
  }

  function showLog(p) {
    for (const row of $("code").children) {
      const text = p.log[row.dataset.line];
      if (!text) continue;
      const out = document.createElement("span");
      out.className = "log";
      out.textContent = text;
      row.appendChild(out);
    }
  }

  function showTest(p) {
    $("ioGot").textContent = p.actual;
    $("io").classList.add(p.actual === p.expected ? "pass" : "fail");
  }

  // Boss code flickers now and then until the round ends.
  let glitchTimer = 0;
  function syncGlitch() {
    clearInterval(glitchTimer);
    if (screen !== "game" || answered() || !isBoss() || isCalm()) return;
    glitchTimer = setInterval(() => {
      const rows = [...$("code").querySelectorAll("button:not(:disabled) code")];
      const row = rows[Math.floor(Math.random() * rows.length)];
      if (!row || document.hidden) return;
      const html = row.innerHTML;
      const text = row.textContent;
      let left = 5;
      const flicker = setInterval(() => {
        left -= 1;
        if (left) row.textContent = text.replace(/\S/g, (c) => (Math.random() < 0.35 ? "#%&/<>01"[Math.floor(Math.random() * 8)] : c));
        else { clearInterval(flicker); row.innerHTML = html; }
      }, 70);
    }, 4500);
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
      const old = save.labs[run.lab] || { stars: 0, best: 0 };
      const earned = starsFor(t);
      record = run.score > old.best;
      if (!old.stars && earned) justLit = run.lab;
      save.labs[run.lab] = { stars: Math.max(old.stars, earned), best: Math.max(old.best, run.score) };
    }
    save.run = null;
    store();
    showResult(run, true, record);
  }

  function showResult(run, justPlayed, record = false) {
    const t = tally(run);
    const lab = run.mode === "lab";
    const daily = run.mode === "daily";
    const earned = lab ? starsFor(t) : 0;
    $("result").style.setProperty("--hue", lab ? labById(run.lab).color : "#FFD24A");
    $("resultStars").hidden = !lab;
    $("resultStars").innerHTML = lab ? stars(earned) : "";
    $("resultTitle").textContent = run.mode === "survival" ? `Survived ${t.solved} ${t.solved === 1 ? "round" : "rounds"}`
      : t.solved === t.total ? "Prod is safe" : t.solved ? `${t.solved} of ${t.total} defused` : "Prod is down";
    $("resultRow").innerHTML = tiles(run.results.slice(-30), !lab);
    $("resultRow").setAttribute("aria-label", `${t.solved} of ${t.total} defused`);
    $("resultTime").hidden = !daily;
    $("resultTime").textContent = clockText(run.ms);
    if (justPlayed) countTo($("resultScore"), 0, run.score); else $("resultScore").textContent = run.score;
    $("resultRecord").hidden = !record || !run.score;
    const rankAt = (n) => CONFIG.ranks.findLast(([min]) => n >= min)[1];
    const before = justPlayed ? rankAt(run.before) : rankAt(save.solved.length);
    $("rankUp").hidden = before === rankAt(save.solved.length);
    $("rankUp").textContent = `Rank up: ${rankAt(save.solved.length)}`;

    const review = run.results.filter((r) => r.kind === "miss").slice(-6);
    $("review").hidden = !review.length;
    $("reviewList").replaceChildren(...review.map((r) => {
      const p = byId.get(r.id);
      const b = document.createElement("button");
      b.type = "button";
      b.className = "btn";
      b.style.setProperty("--hue", p.lab.color);
      b.innerHTML = `${icon(p.lab.id)}${esc(p.title)}`;
      b.onclick = () => begin("retry", [r.id]);
      return b;
    }));

    const nextLab = lab ? LABS[LABS.findIndex((l) => l.id === run.lab) + 1] : null;
    $("btnNextLab").hidden = !nextLab;
    if (nextLab) {
      $("btnNextLab").textContent = `Next: ${nextLab.name}`;
      $("btnNextLab").onclick = () => startLab(nextLab.id);
    }
    $("btnAgain").hidden = daily; // one sprint a day
    $("btnAgain").className = nextLab ? "btn" : "btn btn-go";
    $("btnAgain").onclick = () => (lab ? startLab(run.lab) : run.mode === "survival" ? startSurvival() : begin("retry", run.results.map((r) => r.id)));
    $("btnCopy").className = daily ? "btn btn-go" : "btn";
    $("btnCopy").onclick = () => share(run, t);
    document.body.classList.remove("overdrive");
    show("result", nextLab ? $("btnNextLab") : daily ? $("btnCopy") : $("btnAgain"));
    if (justPlayed && t.solved) sound("finish");
    if (justPlayed && t.clean === t.total) burst($("resultRow"), "#FFD24A", 28);
  }

  function shareText(run, t) {
    const squares = run.results.map((r) => (r.kind === "miss" ? "🟥" : "🟩"));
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

  /* ---------- Home screen demo: one puzzle to try before playing ---------- */

  const DEMO = ["def sum_to_n(n):", "    total = 0", "    for i in range(1, n):", "        total += i", "    return total"];
  const DEMO_BUG = 3;

  function renderDemo() {
    $("demoCode").replaceChildren(...DEMO.map((line, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "line";
      b.innerHTML = `<span class="num">${i + 1}</span><code>${highlight(line)}</code><span class="mark"></span>`;
      b.onclick = () => {
        if (i + 1 !== DEMO_BUG) {
          markLine(b, "fine", "OK");
          replay(b, "shake");
          sound("wrong");
          return;
        }
        b.querySelector("code").innerHTML = highlight("    for i in range(1, n + 1):");
        markLine(b, "add", "Fixed");
        for (const other of $("demoCode").children) other.disabled = true;
        $("demoOut").textContent = "15";
        $("demoOut").className = "good";
        demoScope.set(0);
        burst($("demoScope"), "#4ADE94");
        replay($("btnDaily"), "bump");
        sound("solve");
      };
      return b;
    }));
  }

  function syncScopes() {
    demoScope.run(screen === "home" && !document.hidden);
    gameScope.run(screen === "game" && !document.hidden);
  }

  /* ---------- Settings ---------- */

  function syncSettings() {
    document.body.classList.toggle("calm", isCalm());
    $("btnMotion").textContent = isCalm() ? "Motion: off" : "Motion: on";
    $("btnSound").setAttribute("aria-pressed", String(!save.muted));
    $("btnSound").setAttribute("aria-label", save.muted ? "Turn sound on" : "Turn sound off");
    $("soundOn").toggleAttribute("hidden", save.muted);
    $("soundOff").toggleAttribute("hidden", !save.muted);
    syncScopes();
  }

  let resetTimer = 0;
  function disarmReset() {
    clearTimeout(resetTimer);
    $("btnReset").classList.remove("armed");
    $("btnReset").textContent = "Reset";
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
    goHome();
    toast("Progress erased");
  }

  /* ---------- Controls ---------- */

  $("btnHome").onclick = () => goHome();
  $("btnDaily").onclick = openDaily;
  $("btnSurvival").onclick = startSurvival;
  $("btnResume").onclick = resume;
  for (const t of TOOLS) $(`tool-${t}`).onclick = () => useTool(t);
  $("btnShip").onclick = ship;
  $("btnContinue").onclick = advance;
  $("btnMap").onclick = () => goHome();
  $("btnReset").onclick = reset;
  $("btnMotion").onclick = () => { save.calm = !isCalm(); syncSettings(); store(); };
  $("btnSound").onclick = () => { save.muted = !save.muted; syncSettings(); store(); sound("tool"); };
  osCalm.addEventListener?.("change", syncSettings);

  document.addEventListener("keydown", (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || screen === "home") return;
    if (e.key === "Escape") return goHome();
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
  renderDemo();
  syncSettings();
  goHome(false);
})();

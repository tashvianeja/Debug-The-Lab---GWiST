(() => {
  "use strict";

  const $ = (id) => document.getElementById(id);
  const SAVE_KEY = "gwist_debug_the_lab_v6";
  const LABS = CONFIG.labs;
  const labById = (id) => LABS.find((l) => l.id === id);
  const byId = new Map();
  for (const lab of LABS) for (const p of PUZZLES[lab.id]) byId.set(p.id, { ...p, lab });

  /* ---------- Saved progress ---------- */

  const fresh = () => ({ labs: {}, bestQuick: 0, solved: [], seen: [], run: null, muted: false, calm: null });
  let save = fresh();

  function load() {
    try {
      const d = JSON.parse(localStorage.getItem(SAVE_KEY));
      if (!d || typeof d !== "object") return;
      const ids = (a) => (Array.isArray(a) ? a.filter((id) => byId.has(id)) : []);
      const count = (n) => (Number.isSafeInteger(n) && n > 0 ? n : 0);
      save.solved = [...new Set(ids(d.solved))];
      save.seen = ids(d.seen);
      save.bestQuick = count(d.bestQuick);
      save.muted = d.muted === true;
      save.calm = typeof d.calm === "boolean" ? d.calm : null;
      for (const lab of LABS) {
        const s = d.labs?.[lab.id];
        if (s) save.labs[lab.id] = { stars: Math.min(3, count(s.stars)), best: count(s.best) };
      }
      const r = d.run;
      if (r && Array.isArray(r.ids) && r.ids.length && r.ids.every((id) => byId.has(id))
        && Array.isArray(r.results) && Number.isInteger(r.i) && r.i >= 0 && r.i < r.ids.length
        && r.cur && Array.isArray(r.cur.found) && Array.isArray(r.cur.wrong) && Array.isArray(r.cur.cleared)
        && ["quick", "lab", "retry"].includes(r.mode) && (r.mode !== "lab" || labById(r.lab))) {
        save.run = r;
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
    const scope = { faults: 1, color: "#70C6FF", kick: 0, t: 0 };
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
        const noise = (jitter - Math.floor(jitter) - 0.5) * (near ? 0.35 + near * 0.55 : 0);
        const wave = Math.sin(u * Math.PI * 4 - scope.t * 3) * 0.26 * (1 + scope.kick);
        const y = h * Math.min(0.96, Math.max(0.04, 0.5 + wave * (near ? 0.4 : 1) + noise));
        const isBad = near > 0;
        if (isBad !== bad) {
          if (prev) ctx.stroke();
          ctx.beginPath();
          ctx.strokeStyle = isBad ? "#FF7C8B" : scope.faults ? scope.color : "#4ADE94";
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

    scope.set = (faults, color) => {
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
      else if (kind === "hint") note(660, 0, 0.12, "triangle", 0.06);
      else if (kind === "scan") note(300, 0, 0.35, "triangle", 0.06, 1200);
      else if (kind === "tick") note(900, 0, 0.04, "square", 0.015);
      else if (kind === "finish") [523, 659, 784, 1047].forEach((f, i) => note(f, i * 0.1, 0.2));
    } catch (_) { /* no audio on this device */ }
  }

  function replay(node, cls) {
    node.classList.remove(cls);
    void node.offsetWidth;
    node.classList.add(cls);
  }

  function burst(node, color) {
    if (isCalm()) return;
    const box = node.getBoundingClientRect();
    for (let i = 0; i < 16; i += 1) {
      const bit = document.createElement("i");
      bit.className = "bit";
      bit.style.background = i % 4 ? color : "#fff";
      bit.style.left = `${box.left + box.width / 2}px`;
      bit.style.top = `${box.top + box.height / 2}px`;
      document.body.appendChild(bit);
      const angle = (i / 16) * Math.PI * 2;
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

  function goHome(focus = true) {
    pauseTimer();
    store();
    const n = save.solved.length;
    const at = CONFIG.ranks.findLastIndex(([min]) => n >= min);
    const [from, rank] = CONFIG.ranks[at];
    const to = CONFIG.ranks[at + 1]?.[0];
    $("rankName").textContent = rank;
    $("rankFill").style.transform = `scaleX(${to ? (n - from) / (to - from) : 1})`;
    $("bestQuick").hidden = !save.bestQuick;
    $("bestQuick").textContent = `Best ${save.bestQuick}`;

    const run = save.run;
    $("btnResume").hidden = !run;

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
    show("home", focus ? (run ? $("btnResume") : $("btnQuick")) : null);
  }

  /* ---------- Runs ---------- */

  function draw(labId, n) {
    const pool = PUZZLES[labId].map((p) => p.id);
    let left = pool.filter((id) => !save.seen.includes(id));
    if (left.length < n) {
      // Everything has come up: use the leftovers first, then start this lab's pool again.
      save.seen = save.seen.filter((id) => !pool.includes(id));
      const rest = pool.filter((id) => !left.includes(id));
      left = [...shuffle(left), ...shuffle(rest)];
    } else left = shuffle(left);
    const picked = left.slice(0, n);
    save.seen.push(...picked);
    return picked;
  }

  function shuffle(list) {
    const a = [...list];
    for (let i = a.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  const blank = () => ({ found: [], wrong: [], cleared: [], hint: false, scan: false, ms: 0 });

  function begin(mode, ids, lab = null) {
    save.run = { mode, lab, ids, i: 0, score: 0, streak: 0, results: [], cur: blank(), before: save.solved.length };
    renderPuzzle();
  }
  const startQuick = () => begin("quick", LABS.flatMap((l) => draw(l.id, 1)));
  const startLab = (id) => begin("lab", draw(id, CONFIG.puzzlesPerLab), id);

  /* ---------- Timer: it only drives the speed bonus ---------- */

  let ticker = 0;
  let startedAt = 0;
  let lastSecond = -1;
  const puzzle = () => byId.get(save.run.ids[save.run.i]);
  const answered = () => save.run.results.length > save.run.i;
  const limitMs = () => 1000 * (puzzle().lab.id === "boss" ? CONFIG.scoring.bossSeconds : CONFIG.scoring.seconds);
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
    ticker = setInterval(renderTimer, 200);
    renderTimer();
  }

  function renderTimer() {
    const left = timeLeft();
    const second = Math.ceil((left * limitMs()) / 1000);
    $("timeFill").style.transform = `scaleX(${left})`;
    $("time").classList.toggle("urgent", second <= 5);
    if (second === lastSecond) return;
    $("timeLabel").textContent = `+${speedBonus()}`;
    if (startedAt && second > 0 && second <= 5 && lastSecond > 0) sound("tick");
    lastSecond = second;
    if (!second) clearInterval(ticker);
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

  function renderPuzzle() {
    const run = save.run;
    const p = puzzle();
    const boss = p.bugLines.length === 2;
    $("game").style.setProperty("--hue", p.lab.color);
    $("runSteps").innerHTML = run.ids.map((_, i) => `<i class="${run.results[i]?.kind || (i === run.i ? "now" : "")}"></i>`).join("");
    $("runSteps").setAttribute("aria-label", `Puzzle ${run.i + 1} of ${run.ids.length}`);
    $("puzzleTitle").textContent = p.title;
    $("puzzleLab").innerHTML = `${icon(p.lab.id)}<span class="sr-only">${p.lab.name}</span>`;
    $("scopeBox").className = "scope-box";
    $("ioCall").innerHTML = highlight(p.input);
    $("ioWant").textContent = p.expected;
    $("ioGot").textContent = p.actual;
    $("io").classList.remove("fixed");
    $("task").textContent = boss ? "Tap the 2 broken lines" : "Tap the broken line";
    $("btnWhy").hidden = true;
    $("game").classList.toggle("boss", boss);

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
      if (run.cur.cleared.includes(n)) markLine(b, "fine", "OK");
      return b;
    }));

    renderHud();
    renderScore();
    renderStatus();
    $("say").hidden = true;
    $("tools").hidden = false;
    $("btnContinue").hidden = true;
    $("btnHint").disabled = run.cur.hint;
    $("btnScan").disabled = run.cur.scan;
    if (run.cur.hint) speak(p.hint);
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

  const power = () => (save.run.streak >= 5 ? 3 : save.run.streak >= 3 ? 2 : 1);

  function renderHud() {
    const { streak } = save.run;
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

  function renderStatus() {
    const left = puzzle().bugLines.length - save.run.cur.found.length;
    $("status").innerHTML = Array.from({ length: puzzle().bugLines.length }, (_, i) => `<i class="${i < left ? "" : "ok"}"></i>`).join("");
    $("status").setAttribute("aria-label", `${left} bugs left`);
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
      cur.wrong.push(n);
      run.streak = 0;
      markLine(row, "fine", "OK");
      replay(row, "shake");
      replay($("scopeBox"), "shake");
      $("live").textContent = `Line ${n} is fine`;
      if (p.nearMiss?.[n]) speak(p.nearMiss[n]);
      buzz(60);
      renderHud();
      sound("wrong");
      store();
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

    pauseTimer();
    const s = CONFIG.scoring;
    const clean = !cur.wrong.length && !cur.hint && !cur.scan;
    run.streak += 1;
    const points = (s.base + (p.bugLines.length === 2 ? s.bossBonus : 0) + speedBonus()) * power()
      - (cur.hint ? s.toolCost : 0) - (cur.scan ? s.toolCost : 0);
    run.score += points;
    if (!save.solved.includes(p.id)) save.solved.push(p.id);
    finishPuzzle(clean ? "clean" : "ok");

    burst($("scopeBox"), p.lab.color);
    $("pop").textContent = `+${points}`;
    replay($("pop"), "go");
    replay($("chargeBox"), "bump");
    if (run.streak === 3 || run.streak === 5) {
      $("overText").textContent = `×${power()}`;
      replay($("overText"), "go");
    }
    $("live").textContent = `Fixed. ${bugType(p)}. ${points} points`;
    buzz([20, 40, 20]);
    sound("solve", run.streak - 1);
  }

  function skip() {
    if (answered()) return;
    pauseTimer();
    save.run.streak = 0;
    finishPuzzle("skip");
    $("live").textContent = `Skipped. ${bugType(puzzle())}`;
  }

  function finishPuzzle(kind) {
    const run = save.run;
    run.results.push({ id: puzzle().id, kind });
    $("runSteps").children[run.i].className = kind;
    syncGlitch();
    renderHud();
    renderScore();
    showPatch(puzzle());
    $("tools").hidden = true;
    $("say").hidden = true;
    $("btnContinue").hidden = false;
    $("btnContinue").textContent = run.i + 1 < run.ids.length ? "Next" : "Finish";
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
    $("task").textContent = bugType(p);
    $("btnWhy").hidden = false;
    $("btnWhy").setAttribute("aria-expanded", "false");
    // Keep the fix above the sticky button on phones.
    $("code").querySelector(".cut, .add")?.scrollIntoView({ block: "center", behavior: isCalm() ? "auto" : "smooth" });
    $("io").classList.add("fixed");
    $("ioGot").textContent = p.expected;
  }

  function hint() {
    if (answered() || save.run.cur.hint) return;
    save.run.cur.hint = true;
    $("btnHint").disabled = true;
    speak(puzzle().hint);
    sound("hint");
    store();
  }

  // Sweep the code and rule out half of the lines that are fine.
  function scan() {
    const { cur } = save.run;
    if (answered() || cur.scan) return;
    const p = puzzle();
    const safe = shuffle(p.lines.map((_, i) => i + 1)
      .filter((n) => !p.bugLines.includes(n) && !cur.wrong.includes(n)));
    cur.scan = true;
    cur.cleared = safe.slice(0, Math.ceil(safe.length / 2));
    $("btnScan").disabled = true;
    replay($("console"), "scanning");
    for (const n of cur.cleared) markLine($("code").querySelector(`[data-line="${n}"]`), "fine", "OK");
    $("live").textContent = `Lines ${cur.cleared.join(", ")} are fine`;
    sound("scan");
    store();
  }

  function toggleWhy() {
    const open = $("btnWhy").getAttribute("aria-expanded") !== "true";
    $("btnWhy").setAttribute("aria-expanded", String(open));
    if (open) speak(puzzle().explanation); else $("say").hidden = true;
  }

  // Boss code flickers now and then until both bugs are fixed.
  let glitchTimer = 0;
  function syncGlitch() {
    clearInterval(glitchTimer);
    if (screen !== "game" || answered() || puzzle().bugLines.length < 2 || isCalm()) return;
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
    const run = save.run;
    if (run.i + 1 >= run.ids.length) return showResult();
    run.i += 1;
    run.cur = blank();
    renderPuzzle();
  }

  /* ---------- Results ---------- */

  function showResult() {
    const run = save.run;
    save.run = null;
    const total = run.ids.length;
    const clean = run.results.filter((r) => r.kind === "clean").length;
    const solved = run.results.filter((r) => r.kind !== "skip").length;
    const earned = clean === total ? 3 : solved >= total - 1 && clean >= Math.ceil(total / 2) ? 2 : solved >= Math.ceil(total / 2) ? 1 : 0;

    let record = false;
    if (run.mode === "quick") {
      record = run.score > save.bestQuick;
      save.bestQuick = Math.max(save.bestQuick, run.score);
    } else if (run.mode === "lab") {
      const old = save.labs[run.lab] || { stars: 0, best: 0 };
      record = run.score > old.best;
      if (!old.stars && earned) justLit = run.lab;
      save.labs[run.lab] = { stars: Math.max(old.stars, earned), best: Math.max(old.best, run.score) };
    }
    store();

    $("result").style.setProperty("--hue", run.lab ? labById(run.lab).color : "#FFD24A");
    $("resultTitle").textContent = solved === 0 ? "Not this time"
      : clean === total ? "Every bug, first try" : solved === total ? "All bugs fixed" : `${solved} of ${total} bugs fixed`;
    $("resultStars").innerHTML = stars(earned);
    $("resultStars").hidden = run.mode === "retry";
    countTo($("resultScore"), 0, run.score);
    $("resultRecord").hidden = !record || !run.score;
    $("resultRow").innerHTML = run.results.map((r) => `<i class="${r.kind}"></i>`).join("");
    $("resultRow").setAttribute("aria-label", `${clean} of ${total} solved first try`);
    const rankAt = (n) => CONFIG.ranks.findLast(([min]) => n >= min)[1];
    $("rankUp").hidden = rankAt(run.before) === rankAt(save.solved.length);
    $("rankUp").textContent = `Rank up: ${rankAt(save.solved.length)}`;

    const review = run.results.filter((r) => r.kind !== "clean");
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

    const nextLab = run.mode === "lab" ? LABS[LABS.findIndex((l) => l.id === run.lab) + 1] : null;
    $("btnNextLab").hidden = !nextLab;
    if (nextLab) {
      $("btnNextLab").textContent = `Next: ${nextLab.name}`;
      $("btnNextLab").onclick = () => startLab(nextLab.id);
    }
    $("btnAgain").className = nextLab ? "btn" : "btn btn-go";
    $("btnAgain").onclick = () => (run.mode === "lab" ? startLab(run.lab) : startQuick());
    $("btnCopy").onclick = () => copyScore(run, solved);
    document.body.classList.remove("overdrive");
    show("result", nextLab ? $("btnNextLab") : $("btnAgain"));
    if (solved) sound("finish");
    if (earned === 3) burst($("resultStars"), "#FFD24A");
  }

  async function copyScore(run, solved) {
    const squares = run.results.map((r) => ({ clean: "🟩", ok: "🟨", skip: "⬛" }[r.kind])).join("");
    const name = run.mode === "lab" ? labById(run.lab).name : run.mode === "quick" ? "Quick play" : "Retry";
    const text = `Debug the Lab: ${name}\n${squares} ${solved}/${run.ids.length}\n${run.score} points`;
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
    toast(ok ? "Score copied" : "Could not copy the score on this device");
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
        replay($("btnQuick"), "bump");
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
  $("btnQuick").onclick = startQuick;
  $("btnResume").onclick = () => {
    if (answered()) advance(); else renderPuzzle();
  };
  $("btnHint").onclick = hint;
  $("btnScan").onclick = scan;
  $("btnWhy").onclick = toggleWhy;
  $("btnSkip").onclick = skip;
  $("btnContinue").onclick = advance;
  $("btnMap").onclick = () => goHome();
  $("btnReset").onclick = reset;
  $("btnMotion").onclick = () => { save.calm = !isCalm(); syncSettings(); store(); };
  $("btnSound").onclick = () => { save.muted = !save.muted; syncSettings(); store(); sound("hint"); };
  osCalm.addEventListener?.("change", syncSettings);

  document.addEventListener("keydown", (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || screen === "home") return;
    if (e.key === "Escape") return goHome();
    if (screen !== "game" || answered()) return;
    if (/^[1-9]$/.test(e.key)) $("code").querySelector(`[data-line="${e.key}"]`)?.click();
    else if (e.key.toLowerCase() === "h") hint();
    else if (e.key.toLowerCase() === "s") scan();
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

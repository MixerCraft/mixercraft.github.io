// MixerCraft website: menu, theme, search, picture viewer, controller filter, the newest version, and the
// small working mixer on the home page. Every page also works without it.
"use strict";
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

// ---------- menu and theme ----------

const menuButton = $(".menu-btn");
menuButton?.addEventListener("click", () => {
  const open = $("#menu").classList.toggle("open");
  menuButton.setAttribute("aria-expanded", open);
});
$("[data-theme-toggle]")?.addEventListener("click", () => {
  const root = document.documentElement;
  root.dataset.theme = root.dataset.theme === "light" ? "dark" : "light";
  try { localStorage.setItem("theme", root.dataset.theme); } catch { /* private window */ }
});

// ---------- the newest version ----------
// The page is built with the newest version of the time; this catches one released since.

const newer = (a, b) => {
  const [x, y] = [a, b].map((v) => v.split(".").map(Number));
  for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] > y[i];
  return false;
};
async function newestVersion() {
  const shown = $("[data-version]")?.textContent;
  if (!shown) return;
  let found;
  try { found = JSON.parse(sessionStorage.getItem("release")); } catch { /* not saved */ }
  if (!found) {
    const reply = await fetch("https://api.github.com/repos/MixerCraft/MixerCraft/releases?per_page=10");
    if (!reply.ok) return;
    found = (await reply.json())
      .filter((r) => !r.draft && /^v\d+\.\d+\.\d+$/.test(r.tag_name))
      .map((r) => ({ version: r.tag_name.slice(1), date: r.published_at, zip: r.assets.find((a) => a.name.endsWith("-windows-x64.zip"))?.browser_download_url }))
      .filter((r) => r.zip?.startsWith("https://github.com/MixerCraft/"))
      .reduce((best, r) => (!best || newer(r.version, best.version) ? r : best), null);
    if (!found) return;
    try { sessionStorage.setItem("release", JSON.stringify(found)); } catch { /* private window */ }
  }
  if (!newer(found.version, shown)) return;
  $$("[data-version]").forEach((el) => { el.textContent = found.version; });
  $$("[data-zip]").forEach((el) => { el.href = found.zip; });
  $$("[data-date]").forEach((el) => { el.textContent = new Date(found.date).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }); });
}
newestVersion().catch(() => {});

// ---------- search ----------

const search = $("dialog.search");
let entries;
async function openSearch() {
  search.showModal();
  $("input", search).select();
  if (entries) return;
  try {
    entries = await (await fetch("/assets/search.json")).json();
    for (const e of entries) e.low = [e.t, e.h, e.b].map((s) => s.toLowerCase());
    runSearch();
  } catch { $("p", search).textContent = "The search could not be loaded. Check your connection and try again."; }
}
function runSearch() {
  const words = $("input", search).value.toLowerCase().split(/\s+/).filter(Boolean);
  const list = $("ul", search), note = $("p", search);
  list.replaceChildren();
  note.textContent = "";
  if (!entries || !words.length) return;
  const hits = [];
  for (const e of entries) {
    let score = 0;
    for (const w of words) {
      // Titles and headings count most, then how often the word itself is used, then parts of words.
      const whole = e.low[2].split(/[^\p{L}\p{N}]+/u).filter((x) => x === w).length;
      const s = (e.low[1].includes(w) ? 12 : 0) + (e.low[0].includes(w) ? (e.h ? 3 : 14) : 0) + Math.min(whole, 6) * 2 + (e.low[2].includes(w) ? 1 : 0);
      if (!s) { score = 0; break; }
      score += s;
    }
    if (score) hits.push([score, e]);
  }
  hits.sort((a, b) => b[0] - a[0]);
  for (const [, e] of hits.slice(0, 12)) {
    const li = document.createElement("li"), a = document.createElement("a"), text = document.createElement("span");
    a.href = e.u;
    a.append(e.h ? `${e.t}: ${e.h}` : e.t);
    const at = Math.max(0, e.low[2].indexOf(words[0]));
    const from = at < 40 ? 0 : e.b.indexOf(" ", at - 40) + 1;
    const piece = e.b.slice(from, from + 130).replace(/\s\S*$/, ""), hit = piece.toLowerCase().indexOf(words[0]);
    if (from) text.append("… ");
    if (hit >= 0) {
      const mark = document.createElement("mark");
      mark.textContent = piece.slice(hit, hit + words[0].length);
      text.append(piece.slice(0, hit), mark, piece.slice(hit + words[0].length));
    } else text.append(piece);
    a.append(text);
    a.addEventListener("click", () => search.close());
    li.append(a);
    list.append(li);
  }
  if (!hits.length) note.textContent = "Nothing matches. Try a shorter word, or the name of the button or page.";
}
$$("[data-search]").forEach((b) => b.addEventListener("click", openSearch));
$("input", search).addEventListener("input", runSearch);
$("input", search).addEventListener("keydown", (e) => {
  if (e.key === "Enter") { e.preventDefault(); $("li a", search)?.click(); }
});
search.addEventListener("keydown", (e) => {
  if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
  const stops = [$("input", search), ...$$("li a", search)];
  const next = stops[stops.indexOf(document.activeElement) + (e.key === "ArrowDown" ? 1 : -1)];
  if (next) { e.preventDefault(); next.focus(); }
});
document.addEventListener("keydown", (e) => {
  if (e.key === "/" && !e.ctrlKey && !e.metaKey && !e.altKey && !e.target.closest("input, select, textarea, dialog")) { e.preventDefault(); openSearch(); }
});

// ---------- pictures ----------

const zoom = $("dialog.zoom");
document.addEventListener("click", (e) => {
  const link = e.target.closest("[data-zoom]");
  if (!link || e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault();
  const big = $("img", zoom);
  big.src = link.href;
  big.alt = $("img", link).alt;
  zoom.showModal();
});
for (const d of [zoom, search]) d.addEventListener("click", (e) => { if (e.target === d) d.close(); });

// ---------- controllers ----------

const filter = $("[data-filter]");
if (filter) {
  const items = $$("[data-list] > li");
  const apply = () => {
    const words = filter.q.value.toLowerCase().split(/\s+/).filter(Boolean), maker = filter.maker.value;
    let n = 0;
    for (const li of items) {
      const on = (!maker || li.dataset.maker === maker) && words.every((w) => li.dataset.words.includes(w));
      li.hidden = !on;
      n += on;
    }
    $("output", filter).textContent = `${n} controller${n === 1 ? "" : "s"}`;
    $("[data-none]").hidden = n > 0;
  };
  filter.addEventListener("input", apply);
  filter.addEventListener("submit", (e) => e.preventDefault());
}

// ---------- the working mixer ----------

const rack = $("[data-strips]");
if (rack) {
  const strips = [
    { name: "Game", colour: "cyan", v: 72, loud: 0.95, pace: 5.1 },
    { name: "Voice chat", colour: "violet", v: 85, loud: 0.7, pace: 2.3 },
    { name: "Music", colour: "green", v: 46, loud: 0.9, pace: 7.7 },
    { name: "Browser", colour: "amber", v: 60, loud: 0.55, pace: 3.4 },
    { name: "Microphone", colour: "white", v: 80, loud: 0.6, pace: 1.7 },
    { name: "Master", colour: "white", v: 90, loud: 0.85, pace: 4.2 },
  ];
  const osd = $("[data-osd]");
  let osdTimer;
  const show = (s) => {
    $("b", osd).textContent = s.name;
    $("span", osd).textContent = s.off ? "Muted" : `${s.v}%`;
    $("em", osd).style.width = `${s.off ? 0 : s.v}%`;
    osd.classList.add("show");
    clearTimeout(osdTimer);
    osdTimer = setTimeout(() => osd.classList.remove("show"), 1600);
  };
  for (const s of strips) {
    const el = document.createElement("div");
    el.className = "strip";
    el.style.setProperty("--c", `var(--${s.colour})`);
    el.innerHTML = `<div class="lcd"><b>${s.name}</b><span></span></div><div class="throw"><input type="range" min="0" max="100" aria-label="${s.name} volume"><div class="meter"></div></div><button type="button" class="mute" aria-pressed="false" aria-label="Mute ${s.name}">Mute</button>`;
    const input = $("input", el), mute = $(".mute", el);
    s.meter = $(".meter", el);
    s.level = 0;
    const draw = () => {
      input.style.setProperty("--v", `${s.v}%`);
      $(".lcd span", el).textContent = s.off ? "Muted" : `${s.v}%`;
      el.classList.toggle("off", !!s.off);
      mute.setAttribute("aria-pressed", !!s.off);
    };
    input.value = s.v;
    input.addEventListener("input", () => { s.v = +input.value; draw(); show(s); });
    mute.addEventListener("click", () => { s.off = !s.off; draw(); show(s); });
    draw();
    rack.append(el);
  }
  // Level meters: they run only while the mixer is on screen, and stand still if motion is unwelcome.
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  let visible = false, running = false;
  const frame = (now) => {
    const t = now / 1000;
    for (const s of strips) {
      const beat = 0.55 + 0.45 * Math.abs(Math.sin(t * s.pace)) * (0.7 + 0.3 * Math.sin(t * s.pace * 2.7 + s.v));
      const want = s.off ? 0 : (s.v / 100) * s.loud * (still.matches ? 0.8 : beat);
      s.level = still.matches ? want : s.level + (want - s.level) * (want > s.level ? 0.35 : 0.08);
      s.meter.style.setProperty("--dark", (1 - s.level).toFixed(3));
    }
    if (visible) requestAnimationFrame(frame); else running = false;
  };
  new IntersectionObserver(([e]) => {
    visible = e.isIntersecting;
    if (visible && !running) { running = true; requestAnimationFrame(frame); }
  }).observe(rack);

  // The pad: press once, press twice or hold, with MixerCraft's own standard timings.
  const HOLD_MS = 450, GAP_MS = 300;
  const pad = $("[data-pad]"), lcd = $("[data-lcd]");
  let presses = 0, holdTimer, gapTimer, clock, offTimer, held = false, playing = false;
  const say = (title, text, colour, time) => {
    $("b", lcd).textContent = title;
    $("span", lcd).textContent = text;
    lcd.style.setProperty("--c", `var(--${colour})`);
    pad.style.setProperty("--c", `var(--${colour})`);
    pad.classList.add("lit");
    clearTimeout(offTimer);
    if (time) offTimer = setTimeout(() => pad.classList.remove("lit"), time);
  };
  const down = () => {
    if (held) return;
    clearTimeout(gapTimer);
    presses++;
    holdTimer = setTimeout(() => {
      held = true;
      presses = 0;
      const start = performance.now();
      const tick = () => say("Hold", `Recording ${((performance.now() - start) / 1000).toFixed(1)} s`, "red");
      tick();
      clock = setInterval(tick, 100);
    }, HOLD_MS);
  };
  const up = () => {
    clearTimeout(holdTimer);
    if (held) {
      held = false;
      clearInterval(clock);
      say("Hold", "Recording saved", "red", 900);
    } else if (presses) {
      gapTimer = setTimeout(() => {
        if (presses === 1) { playing = !playing; say("Press once", playing ? "Music plays" : "Music pauses", "green", 900); }
        else say("Press twice", "Plays a sound", "amber", 900);
        presses = 0;
      }, GAP_MS);
    }
  };
  pad.addEventListener("pointerdown", (e) => { pad.setPointerCapture(e.pointerId); down(); });
  pad.addEventListener("pointerup", up);
  pad.addEventListener("pointercancel", up);
  pad.addEventListener("contextmenu", (e) => e.preventDefault());
  pad.addEventListener("keydown", (e) => { if ((e.key === " " || e.key === "Enter") && !e.repeat) { e.preventDefault(); down(); } });
  pad.addEventListener("keyup", (e) => { if (e.key === " " || e.key === "Enter") up(); });
}

(() => {
  const root = document.documentElement;
  const theme = document.getElementById("theme");
  const syncTheme = () => {
    const dark = root.dataset.theme !== "light";
    document.getElementById("theme-icon").textContent = dark ? "☀" : "☾";
    theme.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
  };
  syncTheme();
  theme.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "light" ? "dark" : "light";
    try { localStorage.setItem("portfolio-theme", root.dataset.theme); } catch {}
    syncTheme();
  });
  const nav = document.getElementById("navigation"), menu = document.getElementById("menu-toggle");
  function closeMenu() { nav.classList.remove("open"); menu.setAttribute("aria-expanded", "false"); }
  menu.addEventListener("click", () => {
    const open = nav.classList.toggle("open"); menu.setAttribute("aria-expanded", String(open));
  });
  nav.querySelectorAll("a").forEach(a => a.addEventListener("click", closeMenu));
  document.addEventListener("keydown", e => { if (e.key === "Escape") closeMenu(); });
  document.getElementById("year").textContent = new Date().getFullYear();
  const cards = [...document.querySelectorAll("[data-post]")], filters = [...document.querySelectorAll("[data-filter]")];
  const search = document.getElementById("article-search");
  let active = "all";
  const update = () => {
    const query = search.value.trim().toLowerCase();
    let count = 0;
    cards.forEach(card => {
      const match = (active === "all" || card.dataset.category === active) && card.textContent.toLowerCase().includes(query);
      card.hidden = !match;
      if (match) count++;
    });
    document.getElementById("results-count").textContent = count + (count === 1 ? " article" : " articles");
    document.getElementById("empty").hidden = count !== 0;
  };
  if (search) {
    filters.forEach(button => button.addEventListener("click", () => {
      active = button.dataset.filter;
      filters.forEach(b => { b.classList.toggle("active", b === button); b.setAttribute("aria-pressed", String(b === button)); });
      update();
    }));
    search.addEventListener("input", update);
  }
  async function copy(text, button, successLabel) {
    const original = button.textContent;
    try {
      await navigator.clipboard.writeText(text);
      button.textContent = successLabel;
    } catch {
      button.textContent = "Copy unavailable";
    }
    setTimeout(() => button.textContent = original, 1800);
  }
  document.querySelectorAll(".copy-code").forEach(button => button.addEventListener("click", () => copy(button.closest(".code-block").querySelector("code").textContent, button, "Copied")));
  document.querySelectorAll(".copy-link").forEach(button => button.addEventListener("click", () => copy(location.href.split("#")[0], button, "Link copied")));
  const writeClipboard = async text => {
    try { await navigator.clipboard.writeText(text); return true; }
    catch {
      const area = document.createElement("textarea");
      area.value = text;
      area.setAttribute("readonly", "");
      area.style.position = "fixed";
      area.style.left = "-9999px";
      document.body.appendChild(area);
      area.select();
      const ok = document.execCommand("copy");
      area.remove();
      return ok;
    }
  };
  document.querySelectorAll(".copy-email").forEach(button => button.addEventListener("click", async () => {
    const original = button.getAttribute("aria-label");
    const status = button.querySelector(".copy-status");
    const ok = await writeClipboard(button.dataset.copy);
    button.classList.toggle("copied", ok);
    button.classList.toggle("failed", !ok);
    button.setAttribute("aria-label", ok ? "Copied" : "Copy unavailable");
    if (status) status.textContent = ok ? "Copied" : "Copy unavailable";
    setTimeout(() => {
      button.classList.remove("copied", "failed");
      button.setAttribute("aria-label", original);
      if (status) status.textContent = "";
    }, 1600);
  }));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const syncSvgMotion = () => {
    document.querySelectorAll("svg").forEach(svg => {
      if (reduceMotion.matches) svg.pauseAnimations?.();
      else svg.unpauseAnimations?.();
    });
  };
  syncSvgMotion();
  reduceMotion.addEventListener("change", syncSvgMotion);
  const counters = [...document.querySelectorAll("[data-count]")];
  const renderCount = (el, value) => {
    el.textContent = `${el.dataset.prefix || ""}${value}${el.dataset.suffix || ""}`;
  };
  if (counters.length) {
    const seen = new WeakSet();
    const countObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting || seen.has(entry.target)) return;
        seen.add(entry.target);
        const el = entry.target;
        const end = Number(el.dataset.count);
        if (reduceMotion.matches) { renderCount(el, end); return; }
        const start = performance.now();
        const tick = now => {
          const t = Math.min(1, (now - start) / 900);
          renderCount(el, Math.round(end * (1 - Math.pow(1 - t, 3))));
          if (t < 1) requestAnimationFrame(tick);
        };
        renderCount(el, 0);
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.45 });
    counters.forEach(el => countObserver.observe(el));
  }
  const timeline = document.querySelector(".timeline");
  if (timeline) {
    const jobs = [...timeline.querySelectorAll(".timeline-job")];
    if (!reduceMotion.matches) timeline.classList.add("timeline-ready");
    const jobObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => { if (entry.isIntersecting) entry.target.classList.add("in-view"); });
    }, { threshold: 0.28, rootMargin: "0px 0px -8% 0px" });
    jobs.forEach(job => jobObserver.observe(job));
    const updateTimeline = () => {
      const rect = timeline.getBoundingClientRect();
      const progress = Math.min(1, Math.max(0, (window.innerHeight * 0.62 - rect.top) / Math.max(rect.height, 1)));
      timeline.style.setProperty("--progress", reduceMotion.matches ? "1" : String(progress));
    };
    updateTimeline();
    addEventListener("scroll", updateTimeline, { passive: true });
    addEventListener("resize", updateTimeline);
  }
  document.querySelectorAll(".blog-wave").forEach(surface => {
    const ink = surface.getContext("2d");
    let frame = 0, last = 0, phase = 0, w = 0, h = 0;
    const size = () => {
      const ratio = Math.min(devicePixelRatio || 1, 1.75);
      w = surface.clientWidth; h = surface.clientHeight;
      surface.width = w * ratio; surface.height = h * ratio;
      ink.setTransform(ratio, 0, 0, ratio, 0, 0);
      paint();
    };
    const paint = () => {
      ink.clearRect(0, 0, w, h);
      const light = root.dataset.theme === "light";
      const colors = ink.createLinearGradient(0, 0, w, 0);
      colors.addColorStop(0, light ? "#2563eb" : "#637cff");
      colors.addColorStop(.45, light ? "#7c3aed" : "#ae87ff");
      colors.addColorStop(1, light ? "#c026d3" : "#f869c8");
      ink.strokeStyle = colors;
      const count = w < 760 ? 18 : 32, steps = Math.min(220, Math.ceil(w / 5));
      const base = surface.classList.contains("blog-wave") ? h * .52 : h * .93;
      for (let j = 0; j < count; j++) {
        const f = j / (count - 1), a = phase + f * 2.5;
        ink.beginPath();
        for (let k = 0; k <= steps; k++) {
          const u = k / steps, x = w * u;
          const spread = surface.classList.contains("blog-wave") ? .16 : .08;
          const y = base + h * ((f - .5) * spread + .028 * Math.sin(u * 11 + a) + .016 * Math.sin(u * 17 - phase * .8 - f * 4));
          ink.lineTo(x, y);
        }
        ink.lineWidth = j % 6 === 0 ? 1.2 : .7;
        ink.globalAlpha = (light ? .08 : .08) + .2 * (1 - f);
        ink.stroke();
        if (j % 3 === 0) {
          ink.setLineDash([1.2, 13]);
          ink.lineDashOffset = -phase * 45 - j * 3;
          ink.globalAlpha = light ? .28 : .48;
          ink.lineWidth = 2.3;
          ink.stroke();
          ink.setLineDash([]);
        }
      }
      ink.globalAlpha = 1;
    };
    const tick = t => {
      if (reduceMotion.matches || document.hidden) return;
      if (t - last >= 32) {
        phase += Math.min(t - last, 50) * .00055;
        last = t;
        paint();
      }
      frame = requestAnimationFrame(tick);
    };
    const run = () => {
      cancelAnimationFrame(frame);
      paint();
      if (!reduceMotion.matches && !document.hidden) frame = requestAnimationFrame(tick);
    };
    size();
    run();
    addEventListener("resize", size);
    document.addEventListener("visibilitychange", run);
    reduceMotion.addEventListener("change", run);
    theme.addEventListener("click", () => paint());
  });
  const charts = [...document.querySelectorAll(".viz-compare")];
  if (charts.length && !reduceMotion.matches && "IntersectionObserver" in window) {
    const chartObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("cmp-in");
        chartObserver.unobserve(entry.target);
      });
    }, { threshold: .4 });
    charts.forEach(chart => { chart.classList.add("cmp-ready"); chart.getBoundingClientRect(); chartObserver.observe(chart); });
  }
  const pipeline = document.querySelector(".hero-pipeline");
  if (pipeline) {
    const hero = pipeline.parentElement;
    const detail = pipeline.querySelector(".detail");
    const flow = pipeline.querySelector("#hero-flow");
    const profile = hero.querySelector(".hero-profile");
    const inner = hero.querySelector(".hero-inner");
    const n = v => Math.round(v * 10) / 10;
    const tint = (x, w) => {
      const stops = [[89, 214, 246], [133, 140, 255], [167, 135, 255], [216, 168, 249]];
      const t = Math.min(2.999, Math.max(0, x / w * 3));
      const i = Math.floor(t), f = t - i;
      return `rgb(${stops[i].map((c, k) => Math.round(c + (stops[i + 1][k] - c) * f)).join(",")})`;
    };
    const rounded = (pts, r) => {
      const p = pts.filter((q, i) => !i || q[0] !== pts[i - 1][0] || q[1] !== pts[i - 1][1]);
      let d = `M${n(p[0][0])} ${n(p[0][1])}`;
      for (let i = 1; i < p.length - 1; i++) {
        const [ax, ay] = p[i - 1], [bx, by] = p[i], [cx, cy] = p[i + 1];
        const l1 = Math.hypot(bx - ax, by - ay), l2 = Math.hypot(cx - bx, cy - by);
        const k = Math.min(r, l1 / 2, l2 / 2);
        d += `L${n(bx - (bx - ax) / l1 * k)} ${n(by - (by - ay) / l1 * k)}Q${n(bx)} ${n(by)} ${n(bx + (cx - bx) / l2 * k)} ${n(by + (cy - by) / l2 * k)}`;
      }
      const [ex, ey] = p[p.length - 1];
      return `${d}L${n(ex)} ${n(ey)}`;
    };
    const draw = () => {
      const W = hero.clientWidth, H = hero.clientHeight;
      if (!W || !H) return;
      const hr = hero.getBoundingClientRect();
      const rel = r => ({ l: r.left - hr.left, t: r.top - hr.top, r: r.right - hr.left, b: r.bottom - hr.top });
      const lines = sel => { const rg = document.createRange(); rg.selectNodeContents(hero.querySelector(sel)); return [...rg.getClientRects()].filter(r => r.width > 1).map(rel); };
      const kids = sel => [...hero.querySelector(sel).children].map(c => rel(c.getBoundingClientRect()));
      const copy = [".hero-copy .eyebrow", ".hero h1", ".hero-title", ".hero-dek"].flatMap(lines)
        .concat(kids(".hero-actions"), kids(".hero-identity"));
      const P = { l: inner.offsetLeft + profile.offsetLeft, t: inner.offsetTop + profile.offsetTop };
      P.r = P.l + profile.offsetWidth; P.b = P.t + profile.offsetHeight;
      const small = W < 900;
      const rad = small ? 9 : 14;
      let seed = 11;
      const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
      const cols = Math.max(4, Math.round(W / (small ? 96 : 132)));
      const rows = Math.max(5, Math.round(H / (small ? 84 : 100)));
      const cw = W / cols, ch = H / rows;
      // Offset lattice of junctions, extended past every edge of the hero.
      const J = [];
      for (let r = -1; r <= rows + 1; r++) {
        const row = [];
        for (let c = -1; c <= cols + 1; c++) {
          const zig = (c + r) % 2 ? 1 : -1;
          row.push([
            c * cw + (r % 2 ? cw * .28 : 0) + (rnd() - .5) * cw * .22,
            r * ch + zig * ch * .2 + (rnd() - .5) * ch * .16,
          ]);
        }
        J.push(row);
      }
      const R = J.length, Cn = J[0].length;
      const near = (x, y, m) => copy.some(q => x > q.l - m && x < q.r + m && y > q.t - m * 2.2 && y < q.b + m * 2.2);
      const traces = [], nodes = [], pulses = [];
      const trace = (pts, sub) => traces.push(`<path class="trace${sub ? " sub" : ""}" d="${rounded(pts, rad)}"/>`);
      const node = ([x, y], sq) => {
        if (x < 6 || x > W - 6 || y < 6 || y > H - 6 || near(x, y, 10)) return;
        if (x > P.l - 8 && x < P.r + 8 && y > P.t - 8 && y < P.b + 8) return;
        const c = tint(x, W), s = small ? .72 : .9;
        const shape = sq
          ? `<rect x="-6" y="-6" width="12" height="12" rx="3.5"/><rect class="core" x="-2" y="-2" width="4" height="4" rx="1" fill="${c}"/>`
          : `<circle r="3.4"/><circle class="core" r="1.1" fill="${c}"/>`;
        nodes.push(`<g class="node" stroke="${c}" transform="translate(${n(x)} ${n(y)}) scale(${s})">${shape}</g>`);
      };
      // Route between two junctions with a 45-degree run and short straight ends.
      const link = ([x0, y0], [x1, y1]) => {
        const dx = x1 - x0, dy = y1 - y0, ax = Math.abs(dx), ay = Math.abs(dy);
        if (ax < 1 || ay < 1) return [[x1, y1]];
        if (ax >= ay) {
          const lead = (ax - ay) / 2 * Math.sign(dx);
          return [[x0 + lead, y0], [x1 - lead, y1], [x1, y1]];
        }
        const lead = (ay - ax) / 2 * Math.sign(dy);
        return [[x0, y0 + lead], [x1, y1 - lead], [x1, y1]];
      };
      const key = (r, c) => r * Cn + c;
      const parent = Array.from({ length: R * Cn }, (_, i) => i);
      const find = i => parent[i] === i ? i : (parent[i] = find(parent[i]));
      let edges = [];
      const used = new Set(), degree = new Map(), cellDiag = new Set();
      const add = (r0, c0, r1, c1, strong) => {
        if (r0 < 0 || c0 < 0 || r0 >= R || c0 >= Cn || r1 < 0 || r1 >= R || c1 < 0 || c1 >= Cn) return false;
        const a = key(r0, c0), b = key(r1, c1);
        const id = a < b ? `${a}-${b}` : `${b}-${a}`;
        if (used.has(id)) return false;
        const diag = r0 !== r1 && c0 !== c1;
        const cell = key(Math.min(r0, r1), Math.min(c0, c1));
        if (diag && cellDiag.has(cell)) return false;
        if (diag) cellDiag.add(cell);
        used.add(id);
        edges.push([r0, c0, r1, c1, strong]);
        degree.set(a, (degree.get(a) || 0) + 1);
        degree.set(b, (degree.get(b) || 0) + 1);
        parent[find(a)] = find(b);
        return true;
      };
      const walk = (r, c, dr, dc, keep) => {
        let d = "", len = 0;
        while (true) {
          const options = dr ? [[r + dr, c], [r + dr, c - 1], [r + dr, c + 1]] : [[r, c + dc], [r - 1, c + dc], [r + 1, c + dc]];
          const first = rnd() < .45 ? options[1 + Math.floor(rnd() * 2)] : options[0];
          const next = [first, ...options].find(([nr, nc]) => J[nr]?.[nc] && keep(J[nr][nc]) && add(r, c, nr, nc, true));
          if (!next) break;
          const [nr, nc] = next;
          const pts = [J[r][c], ...link(J[r][c], J[nr][nc])];
          for (let i = 1; i < pts.length; i++) len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
          const seg = rounded(pts, rad);
          d += d ? seg.replace(/^M[^L]+/, "") : seg;
          r = nr; c = nc;
        }
        if (len > 240) pulses.push([d, len]);
      };
      // Main routes wander across the hero, stepping between rows.
      for (let start = 1; start < R - 1; start += 3) {
        walk(start, 0, 0, 1, ([, y]) => Math.abs(y - J[start][0][1]) <= ch * 1.3);
      }
      const candidates = [];
      for (let r = 0; r < R; r++) for (let c = 0; c < Cn; c++) {
        candidates.push([r, c, r, c + 1], [r, c, r + 1, c], [r, c, r + 1, c + 1], [r, c + 1, r + 1, c]);
      }
      for (let i = candidates.length - 1; i > 0; i--) {
        const j = Math.floor(rnd() * (i + 1));
        [candidates[i], candidates[j]] = [candidates[j], candidates[i]];
      }
      const valid = candidates.filter(([r0, c0, r1, c1]) => r0 >= 0 && c0 >= 0 && r0 < R && c0 < Cn && r1 < R && c1 >= 0 && c1 < Cn);
      valid.forEach(e => { if (find(key(e[0], e[1])) !== find(key(e[2], e[3]))) add(...e, false); });
      valid.forEach(e => {
        const diag = e[0] !== e[2] && e[1] !== e[3];
        if (rnd() < (diag ? .2 : .08) && (degree.get(key(e[0], e[1])) || 0) < 4) add(...e, false);
      });
      const inside = (r, c) => { const [x, y] = J[r][c]; return x > 0 && x < W && y > 0 && y < H; };
      const loose = (r, c) => degree.get(key(r, c)) === 1 && inside(r, c);
      // Close off loose ends inside the hero so every visible line joins the network.
      valid.forEach(e => { if (loose(e[0], e[1]) || loose(e[2], e[3])) add(...e, false); });
      let pruned = true;
      while (pruned) {
        pruned = false;
        edges = edges.filter(([r0, c0, r1, c1, strong]) => {
          if (strong || !(loose(r0, c0) || loose(r1, c1))) return true;
          degree.set(key(r0, c0), degree.get(key(r0, c0)) - 1);
          degree.set(key(r1, c1), degree.get(key(r1, c1)) - 1);
          pruned = true;
          return false;
        });
      }
      edges.forEach(([r0, c0, r1, c1, strong]) => {
        const a = J[r0][c0];
        trace([a, ...link(a, J[r1][c1])], !strong);
      });
      degree.forEach((d, k) => {
        if (d >= 3 || (d === 2 && rnd() < .35) || (d === 1 && inside(Math.floor(k / Cn), k % Cn))) node(J[Math.floor(k / Cn)][k % Cn], d >= 4 || rnd() < .18);
      });
      // Hide the grid behind each block of content, with a soft falloff around it.
      const blocks = [".hero-copy .eyebrow", ".hero h1", ".hero-title", ".hero-dek"].map(lines)
        .concat([kids(".hero-actions"), kids(".hero-identity")])
        .filter(rs => rs.length)
        .map(rs => ({ l: Math.min(...rs.map(q => q.l)), t: Math.min(...rs.map(q => q.t)), r: Math.max(...rs.map(q => q.r)), b: Math.max(...rs.map(q => q.b)) }));
      const m = small ? 12 : 20;
      const holes = pad => blocks.map((q, i) => {
        const next = blocks[i + 1];
        const bottom = next ? Math.max(q.b, next.t) : q.b;
        return `<rect x="${n(q.l - pad)}" y="${n(q.t - pad)}" width="${n(q.r - q.l + pad * 2)}" height="${n(bottom - q.t + pad * 2)}" rx="${pad}"/>`;
      }).join("");
      const mask = `<defs><filter id="hero-soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="${small ? 8 : 12}"/></filter>`
        + `<mask id="hero-read" maskUnits="userSpaceOnUse" x="0" y="0" width="${W}" height="${H}"><rect width="${W}" height="${H}" fill="#fff"/><g fill="#000" filter="url(#hero-soft)">${holes(m * 1.6)}</g><g fill="#000">${holes(m * .4)}</g></mask></defs>`;
      const motion = pulses.map(([d, len], i) => {
        const L = Math.round(len);
        const tone = i % 2 ? "lavender" : "cyan";
        const period = Math.max(8, L / 140);
        const base = `--len:${L}px;--period:${period.toFixed(1)}s;--lead:-${((i * 3.1) % period).toFixed(1)}s`;
        const part = (cls, dash) => `<path class="pulse ${tone} ${cls}" pathLength="${L}" d="${d}" style="${base};--shift:${dash}px;stroke-dasharray:${dash} ${n(L - dash)}"/>`;
        return part("trail t3", 26) + part("trail t2", 16) + part("trail t1", 8) + part("glow", .01) + part("head", .01);
      }).join("");
      pipeline.setAttribute("viewBox", `0 0 ${W} ${H}`);
      flow.setAttribute("x2", W);
      detail.innerHTML = `${mask}<g mask="url(#hero-read)">${traces.join("")}${motion}<g opacity=".85">${nodes.join("")}</g></g>`;
    };
    let queued = 0;
    const schedule = () => { cancelAnimationFrame(queued); queued = requestAnimationFrame(draw); };
    draw();
    document.fonts?.ready.then(schedule);
    if ("ResizeObserver" in window) new ResizeObserver(schedule).observe(hero);
    else addEventListener("resize", schedule);
  }
})();

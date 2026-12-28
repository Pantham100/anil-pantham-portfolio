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
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  document.querySelectorAll(".hero-wave, .blog-wave").forEach(surface => {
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
})();

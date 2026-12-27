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
})();

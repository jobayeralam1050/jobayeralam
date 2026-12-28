(() => {
  const root = document.documentElement, nav = document.getElementById("nav"),
    menu = document.querySelector(".menu-btn"), up = document.querySelector(".to-top");
  document.querySelector(".theme").addEventListener("click", () => {
    const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    try { localStorage.setItem("theme", root.dataset.theme); } catch (e) {}
  });
  const close = () => {
    nav.classList.remove("open"); menu.setAttribute("aria-expanded", "false");
    document.querySelectorAll(".drop").forEach(d => { d.classList.remove("open"); d.querySelector("button").setAttribute("aria-expanded", "false"); });
  };
  menu.addEventListener("click", () => menu.setAttribute("aria-expanded", nav.classList.toggle("open")));
  document.querySelectorAll(".drop > button").forEach(b => b.addEventListener("click", () => {
    b.setAttribute("aria-expanded", b.parentElement.classList.toggle("open"));
  }));
  nav.addEventListener("click", e => { if (e.target.closest("a")) { close(); document.activeElement.blur(); } });
  document.addEventListener("keydown", e => { if (e.key === "Escape") close(); });
  addEventListener("scroll", () => up.classList.toggle("show", scrollY > 500), { passive: true });
})();

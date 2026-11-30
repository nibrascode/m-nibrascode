(function () {
  var key = "nibras-theme";
  function current() {
    return document.documentElement.getAttribute("data-theme") || "light";
  }
  function set(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    try { localStorage.setItem(key, theme); } catch (e) {}
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      var next = theme === "dark" ? "light" : "dark";
      btn.setAttribute("aria-label", btn.getAttribute("data-label-" + next) || next);
      btn.setAttribute("title", btn.getAttribute("data-label-" + next) || next);
    }
  }
  document.addEventListener("click", function (e) {
    var btn = e.target.closest && e.target.closest("#theme-toggle");
    if (!btn) return;
    set(current() === "dark" ? "light" : "dark");
  });
})();

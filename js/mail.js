/* Anti-spam : l'adresse e-mail n'est jamais écrite en clair dans le HTML.
   Les robots qui aspirent les pages ne la trouvent pas ; les visiteurs voient un lien normal. */
(function () {
  var u = "jldigitalstore", h = "outlook.com", m = u + "@" + h;
  function run() {
    document.querySelectorAll("a[data-m]").forEach(function (a) {
      a.href = "mailto:" + m;
      a.textContent = m;
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();

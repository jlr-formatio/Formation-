/* Page JL Pix : langue, vidéo selon la langue, et message prérempli pour la liste d'ouverture.
   L'adresse n'est pas écrite en clair (anti-spam). Rien n'est envoyé sans que le visiteur envoie lui-même son e-mail. */
(function () {
  var d = document, h = d.documentElement, m = "jldigitalstore" + "@" + "outlook.com";
  var T = { fr: ["JL Pix : je veux être prévenu de l'ouverture", "Bonjour,\n\nPrévenez-moi à l'ouverture de JL Pix.\n\nFormule qui m'intéresse : Gratuit / Standard / Premium / Ultra\nCe que je veux créer : \n"],
            en: ["JL Pix: tell me when it opens", "Hello,\n\nPlease tell me when JL Pix opens.\n\nPlan I'm interested in: Free / Standard / Premium / Ultra\nWhat I want to create: \n"] };
  /* Safari (iPhone, iPad, Mac) exige des réponses partielles que l'hébergeur ne donne pas : on lui remet le fichier entier. */
  var safari = /^((?!chrome|chromium|android|crios|fxios|edg).)*safari/i.test(navigator.userAgent) || /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1), local;
  function charger(v, u) {
    if (!safari || !window.fetch) { v.src = u; return; }
    v.dataset.u = u;
    fetch(u).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (b) {
      if (v.dataset.u !== u) return; if (local) URL.revokeObjectURL(local); local = URL.createObjectURL(new Blob([b], { type: "video/mp4" })); v.src = local;
    }).catch(function () { v.src = u; });
  }
  function appliquer(l) {
    h.lang = l; h.setAttribute("data-l", l); d.title = l === "fr" ? "JL Pix : créez vos vidéos et publiez-les sur vos réseaux" : "JL Pix: create your videos and publish them to your networks";
    d.querySelectorAll("[data-liste]").forEach(function (a) { a.href = "mailto:" + m + "?subject=" + encodeURIComponent(T[l][0]) + "&body=" + encodeURIComponent(T[l][1]); });
    var v = d.getElementById("film"); if (v && v.dataset.l !== l) { v.dataset.l = l; v.poster = "/img/jl-pix/video-" + l + ".jpg"; charger(v, "/video/jl-pix-" + l + ".mp4"); }
  }
  appliquer(h.getAttribute("data-l") || "fr");
  d.addEventListener("click", function (e) {
    var b = e.target.closest("[data-lang]"); if (b) { appliquer(b.dataset.lang); try { localStorage.setItem("jl-sales-lang", b.dataset.lang); } catch (x) {} return; }
    if (e.target.closest("[data-liste]")) d.getElementById("secours").hidden = false;
  });
})();

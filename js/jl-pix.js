/* Page JL Pix : langue, vidéo selon la langue, et message prérempli pour la liste d'ouverture.
   L'adresse n'est pas écrite en clair (anti-spam). Rien n'est envoyé sans que le visiteur envoie lui-même son e-mail. */
(function () {
  var d = document, h = d.documentElement, m = "jldigitalstore" + "@" + "outlook.com";
  var T = { fr: ["JL Pix : je veux être prévenu de l'ouverture", "Bonjour,\n\nPrévenez-moi à l'ouverture de JL Pix.\n\nFormule qui m'intéresse : Gratuit / Standard / Premium / Ultra\nCe que je veux créer : \n"],
            en: ["JL Pix: tell me when it opens", "Hello,\n\nPlease tell me when JL Pix opens.\n\nPlan I'm interested in: Free / Standard / Premium / Ultra\nWhat I want to create: \n"] };
  function appliquer(l) {
    h.lang = l; h.setAttribute("data-l", l); d.title = l === "fr" ? "JL Pix : créez vos vidéos et publiez-les sur vos réseaux" : "JL Pix: create your videos and publish them to your networks";
    d.querySelectorAll("[data-liste]").forEach(function (a) { a.href = "mailto:" + m + "?subject=" + encodeURIComponent(T[l][0]) + "&body=" + encodeURIComponent(T[l][1]); });
    var v = d.getElementById("film"); if (v && v.dataset.l !== l) { v.dataset.l = l; v.poster = "/img/jl-pix/video-" + l + ".jpg"; v.src = "/video/jl-pix-" + l + ".mp4"; }
  }
  appliquer(h.getAttribute("data-l") || "fr");
  d.addEventListener("click", function (e) {
    var b = e.target.closest("[data-lang]"); if (b) { appliquer(b.dataset.lang); try { localStorage.setItem("jl-sales-lang", b.dataset.lang); } catch (x) {} return; }
    if (e.target.closest("[data-liste]")) d.getElementById("secours").hidden = false;
  });
})();

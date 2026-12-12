/* Cameroun BTP Ongono — interactions légères (aucune dépendance) */
(function () {
  "use strict";

  // Menu public mobile
  var header = document.getElementById("site-header");
  var navToggle = header ? header.querySelector(".nav-toggle") : null;
  if (header && navToggle) {
    navToggle.addEventListener("click", function () {
      var open = header.classList.toggle("nav-open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      navToggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    });
    header.querySelectorAll(".main-nav a").forEach(function (link) {
      link.addEventListener("click", function () {
        header.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
      });
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && header.classList.contains("nav-open")) {
        header.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
        navToggle.focus();
      }
    });
  }

  // Menu latéral d'administration
  var adminSidebar = document.getElementById("admin-sidebar");
  var adminToggle = document.querySelector(".admin-menu-toggle");
  if (adminSidebar && adminToggle) {
    adminToggle.addEventListener("click", function () {
      var open = adminSidebar.classList.toggle("is-open");
      adminToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("click", function (event) {
      if (
        adminSidebar.classList.contains("is-open") &&
        !adminSidebar.contains(event.target) &&
        !adminToggle.contains(event.target)
      ) {
        adminSidebar.classList.remove("is-open");
        adminToggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  // Confirmation avant suppression
  document.querySelectorAll("form[data-confirm]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      if (!window.confirm(form.getAttribute("data-confirm") || "Confirmer cette action ?")) {
        event.preventDefault();
      }
    });
  });

  // Anti double-envoi des formulaires publics
  document.querySelectorAll("form[data-form]").forEach(function (form) {
    form.addEventListener("submit", function () {
      var button = form.querySelector("[data-submit]");
      if (button) {
        button.disabled = true;
        button.textContent = "Envoi en cours…";
      }
    });
  });

  // Compteur de caractères
  document.querySelectorAll("[data-counter]").forEach(function (output) {
    var target = document.getElementById(output.getAttribute("data-counter"));
    if (!target) return;
    var max = target.getAttribute("maxlength") || 0;
    var update = function () {
      output.textContent = target.value.length + (max ? " / " + max : "") + " caractères";
    };
    target.addEventListener("input", update);
    update();
  });

  // Date minimale = aujourd'hui
  var today = new Date().toISOString().slice(0, 10);
  ["preferred_date", "desired_start"].forEach(function (id) {
    var input = document.getElementById(id);
    if (input) input.setAttribute("min", today);
  });

  // Enregistrement du service worker (PWA)
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js").catch(function () {
        /* Le site reste utilisable sans PWA. */
      });
    });
  }
})();

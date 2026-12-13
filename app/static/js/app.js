/* Cameroun BTP Ongono — interactions légères (aucune dépendance) */
(function () {
  "use strict";

  var body = document.body;
  var isStatic = body && body.getAttribute("data-static") === "true";

  // Base du site (racine en Flask, sous-dossier sur GitHub Pages)
  var baseMeta = document.querySelector('meta[name="site-base"]');
  var BASE = (baseMeta && baseMeta.getAttribute("content")) || "/";
  if (BASE.charAt(BASE.length - 1) !== "/") BASE += "/";

  // --- Menu public mobile ---------------------------------------------------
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

  // --- Lien de navigation actif (utile en version statique) -----------------
  (function markActiveNav() {
    var current = window.location.pathname;
    document.querySelectorAll(".main-nav a").forEach(function (link) {
      var url = new URL(link.href, window.location.href);
      var path = url.pathname;
      var isHome = /\/$/.test(path) || /\/index\.html$/.test(path);
      var active = isHome
        ? current === path || /\/index\.html$/.test(current)
        : current === path || current.indexOf(path.replace(/\/$/, "") + "/") === 0;
      if (active) link.classList.add("is-active");
    });
  })();

  // --- Menu latéral d'administration ---------------------------------------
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

  // --- Confirmation avant suppression --------------------------------------
  document.querySelectorAll("form[data-confirm]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      if (!window.confirm(form.getAttribute("data-confirm") || "Confirmer cette action ?")) {
        event.preventDefault();
      }
    });
  });

  // --- Formulaires publics --------------------------------------------------
  // Sur GitHub Pages il n'y a pas de serveur : on prépare la demande dans
  // WhatsApp pour que le visiteur puisse réellement l'envoyer.
  function sendThroughWhatsApp(form) {
    if (!form.reportValidity()) return false;

    var skip = { _csrf: true, website: true };
    var lines = [];
    Array.prototype.forEach.call(form.elements, function (field) {
      if (!field.name || skip[field.name]) return;
      if (field.type === "hidden") return;
      if ((field.type === "checkbox" || field.type === "radio") && !field.checked) return;
      if (typeof field.value !== "string" || !field.value.trim()) return;

      var labelEl = field.id
        ? form.querySelector('label[for="' + field.id + '"]')
        : null;
      var label = labelEl
        ? labelEl.textContent.replace(/\s+/g, " ").trim().replace(/\s*\*$/, "")
        : field.name;
      lines.push(label + " : " + field.value.trim());
    });

    var kind = form.getAttribute("data-kind") === "visite" ? "une visite" : "un devis";
    var text =
      "Bonjour Cameroun BTP Ongono,\n\n" +
      "Je souhaite " + kind + ".\n\n" +
      lines.join("\n") +
      "\n\nMerci de me recontacter pour la suite.";

    var number = body.getAttribute("data-whatsapp") || "";
    var url = "https://wa.me/" + number + "?text=" + encodeURIComponent(text);
    var opened = window.open(url, "_blank", "noopener");
    if (!opened) window.location.href = url;

    var thanks = form.getAttribute("data-thanks");
    if (thanks) {
      window.setTimeout(function () {
        window.location.href = thanks;
      }, 450);
    }
    return true;
  }

  // --- Anti double-envoi des formulaires publics ---------------------------
  document.querySelectorAll("form[data-form]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      if (isStatic) {
        event.preventDefault();
        sendThroughWhatsApp(form);
        return;
      }
      var button = form.querySelector("[data-submit]");
      if (button) {
        button.disabled = true;
        button.textContent = "Envoi en cours…";
      }
    });
  });

  // --- Compteur de caractères ----------------------------------------------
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

  // --- Date minimale = aujourd'hui -----------------------------------------
  var today = new Date().toISOString().slice(0, 10);
  ["preferred_date", "desired_start"].forEach(function (id) {
    var input = document.getElementById(id);
    if (input) input.setAttribute("min", today);
  });

  // --- Révélation au défilement --------------------------------------------
  (function initReveal() {
    var root = document.documentElement;
    var items = Array.prototype.slice.call(
      document.querySelectorAll(".reveal, .workflow-section")
    );
    if (!items.length) return;

    var revealAll = function () {
      items.forEach(function (item) {
        item.classList.add("is-visible");
      });
    };

    var reduceMotion =
      window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    if (reduceMotion || !("IntersectionObserver" in window)) {
      revealAll();
      return;
    }

    // La classe n'est ajoutée qu'une fois l'observateur prêt : si un ancien
    // script ou une erreur empêche cette étape, le contenu reste lisible.
    root.classList.add("reveal-ready");

    try {
      var observer = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              observer.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
      );

      items.forEach(function (item) {
        observer.observe(item);
      });

      // Filet de sécurité : ne jamais laisser un bloc invisible.
      window.setTimeout(revealAll, 4000);
    } catch (error) {
      revealAll();
    }
  })();

  // --- Filtres côté client pour la version statique ------------------------
  (function initStaticFilters() {
    if (!isStatic) return;
    var cards = document.querySelectorAll(
      ".service-card[data-category], .project-card[data-category]"
    );
    if (!cards.length) return;

    function applyFilters() {
      var params = new URLSearchParams(window.location.search);
      var category = params.get("categorie") || "";
      var status = params.get("statut") || "";
      var visible = 0;

      cards.forEach(function (card) {
        var match =
          (!category || card.getAttribute("data-category") === category) &&
          (!status || card.getAttribute("data-status") === status);
        card.style.display = match ? "" : "none";
        if (match) visible += 1;
      });

      document.querySelectorAll(".filter-bar .chip").forEach(function (chip) {
        var link = new URL(chip.href, window.location.href);
        var same =
          (link.searchParams.get("categorie") || "") === category &&
          (link.searchParams.get("statut") || "") === status;
        chip.classList.toggle("is-active", same);
      });

      var grid = document.querySelector(".grid.grid-3");
      if (!grid) return;
      var empty = grid.querySelector(".static-empty");
      if (!visible && !empty) {
        empty = document.createElement("div");
        empty.className = "empty-state static-empty";
        empty.innerHTML =
          "<h2>Aucun résultat pour ce filtre</h2>" +
          "<p>Essayez une autre catégorie ou revenez à la liste complète.</p>";
        grid.appendChild(empty);
      } else if (visible && empty) {
        empty.remove();
      }
    }

    applyFilters();
    window.addEventListener("popstate", applyFilters);
  })();

  // --- Enregistrement du service worker (PWA) ------------------------------
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      var scope = BASE;
      try {
        scope = new URL(BASE, window.location.href).pathname;
      } catch (error) {
        scope = "/";
      }
      navigator.serviceWorker.register(BASE + "sw.js", { scope: scope }).catch(function () {
        /* Le site reste utilisable sans PWA. */
      });
    });
  }
})();

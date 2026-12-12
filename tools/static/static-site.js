/* Compléments pour la version statique (GitHub Pages).
   - filtres Services / Réalisations côté client ;
   - formulaires sans serveur : préparation d'un message WhatsApp ou e-mail. */
(function () {
  "use strict";

  // --- Filtres côté client -------------------------------------------------
  var filterBar = document.querySelector(".filter-bar");
  var grid = document.querySelector(".grid.grid-3");
  var cards = Array.prototype.slice.call(
    document.querySelectorAll(".service-card[data-category], .project-card[data-category]")
  );

  if (filterBar && grid && cards.length) {
    var emptyState = null;

    var getEmptyState = function () {
      if (!emptyState) {
        emptyState = document.createElement("div");
        emptyState.className = "empty-state is-hidden";
        var heading = document.createElement("h2");
        heading.textContent = "Aucun résultat";
        var hint = document.createElement("p");
        hint.textContent = "Aucune fiche ne correspond à ce filtre. Essayez une autre catégorie.";
        emptyState.appendChild(heading);
        emptyState.appendChild(hint);
        grid.appendChild(emptyState);
      }
      return emptyState;
    };

    var applyFilter = function (category, status) {
      var visible = 0;
      cards.forEach(function (card) {
        var matchCategory = !category || card.getAttribute("data-category") === category;
        var matchStatus = !status || card.getAttribute("data-status") === status;
        var show = matchCategory && matchStatus;
        card.classList.toggle("is-hidden", !show);
        if (show) visible += 1;
      });

      filterBar.querySelectorAll(".chip").forEach(function (chip) {
        var url = new URL(chip.href, window.location.href);
        var chipCategory = url.searchParams.get("categorie") || "";
        var chipStatus = url.searchParams.get("statut") || "";
        chip.classList.toggle("is-active", chipCategory === category && chipStatus === status);
      });

      getEmptyState().classList.toggle("is-hidden", visible > 0);
    };

    var readFilter = function () {
      var params = new URLSearchParams(window.location.search);
      return {
        category: params.get("categorie") || "",
        status: params.get("statut") || ""
      };
    };

    filterBar.addEventListener("click", function (event) {
      var chip = event.target.closest ? event.target.closest(".chip") : null;
      if (!chip || !filterBar.contains(chip)) return;
      event.preventDefault();
      var url = new URL(chip.href, window.location.href);
      var category = url.searchParams.get("categorie") || "";
      var status = url.searchParams.get("statut") || "";
      applyFilter(category, status);
      window.history.replaceState(null, "", url.pathname + url.search);
    });

    var initial = readFilter();
    applyFilter(initial.category, initial.status);
  }

  // --- Formulaires : WhatsApp / e-mail ------------------------------------
  var cleanLabel = function (label) {
    return (label || "")
      .replace(/\s*\*\s*$/, "")
      .replace(/\s*\(facultatif\)\s*$/i, "")
      .replace(/\s+/g, " ")
      .trim();
  };

  var collectMessage = function (form) {
    var kind = form.getAttribute("data-kind") || "Demande";
    var lines = [kind + " — Cameroun BTP Ongono", ""];
    form
      .querySelectorAll("input[name], select[name], textarea[name]")
      .forEach(function (field) {
        if (field.type === "hidden" || field.type === "checkbox") return;
        if (field.name === "website") return;
        var value = (field.value || "").trim();
        if (!value) return;
        var labelEl = field.id ? form.querySelector('label[for="' + field.id + '"]') : null;
        var label = labelEl ? cleanLabel(labelEl.textContent) : field.name;
        lines.push(label + " : " + value.replace(/\s*\n\s*/g, " / "));
      });
    return lines.join("\n");
  };

  var buildPanel = function (form, message) {
    var kind = form.getAttribute("data-kind") || "Demande";
    var whatsapp = form.getAttribute("data-wa") || "";
    var email = form.getAttribute("data-email") || "";

    var panel = document.createElement("div");
    panel.className = "notice notice-info static-send-panel";

    var content = document.createElement("div");

    var intro = document.createElement("p");
    var strong = document.createElement("strong");
    strong.textContent = "Votre demande est prête. ";
    intro.appendChild(strong);
    intro.appendChild(
      document.createTextNode(
        "Cette version du site est hébergée en statique : aucune donnée n'est enregistrée ici. " +
          "Choisissez WhatsApp ou l'e-mail pour transmettre votre message."
      )
    );

    var actions = document.createElement("div");
    actions.className = "form-actions";

    var waLink = document.createElement("a");
    waLink.className = "btn btn-primary";
    waLink.href = "https://wa.me/" + whatsapp + "?text=" + encodeURIComponent(message);
    waLink.target = "_blank";
    waLink.rel = "noopener";
    waLink.textContent = "Envoyer par WhatsApp";

    var mailLink = document.createElement("a");
    mailLink.className = "btn btn-secondary";
    mailLink.href =
      "mailto:" +
      email +
      "?subject=" +
      encodeURIComponent(kind + " — Cameroun BTP Ongono") +
      "&body=" +
      encodeURIComponent(message);
    mailLink.textContent = "Envoyer par e-mail";

    var editButton = document.createElement("button");
    editButton.type = "button";
    editButton.className = "chip";
    editButton.textContent = "Modifier ma demande";

    actions.appendChild(waLink);
    actions.appendChild(mailLink);
    actions.appendChild(editButton);
    content.appendChild(intro);
    content.appendChild(actions);
    panel.appendChild(content);

    panel.querySelector(".chip").addEventListener("click", function () {
      panel.remove();
      form.classList.remove("is-hidden");
      var submit = form.querySelector("[data-submit]");
      if (submit) {
        submit.disabled = false;
        submit.textContent = submit.getAttribute("data-original-label") || "Envoyer ma demande";
      }
    });

    return panel;
  };

  document.querySelectorAll("form[data-static-form]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();

      var submit = form.querySelector("[data-submit]");
      if (submit) {
        if (!submit.getAttribute("data-original-label")) {
          submit.setAttribute("data-original-label", submit.textContent.trim());
        }
        submit.disabled = true;
        submit.textContent = "Préparation du message…";
      }

      if (!form.checkValidity()) {
        form.reportValidity();
        if (submit) {
          submit.disabled = false;
          submit.textContent = submit.getAttribute("data-original-label") || "Envoyer ma demande";
        }
        return;
      }

      var message = collectMessage(form);
      var panel = buildPanel(form, message);
      form.parentNode.insertBefore(panel, form);
      form.classList.add("is-hidden");
      panel.scrollIntoView({ behavior: "smooth", block: "center" });
    });
  });
})();

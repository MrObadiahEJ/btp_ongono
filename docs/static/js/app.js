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

// Enregistrement audio client-side
(function () {
  "use strict";

  // Vérifier la prise en charge du MediaRecorder
  if (!window.MediaRecorder) {
    console.log("MediaRecorder non supporté par ce navigateur");
    return;
  }

  var recorder = null;
  var recordedChunks = [];
  var startTime = null;

  // Éléments du DOM
  var recorderElement = document.getElementById("audioRecorder");
  var startBtn = document.getElementById("startBtn");
  var stopBtn = document.getElementById("stopBtn");
  var downloadLink = document.getElementById("downloadLink");
  var fileNameEl = document.getElementById("fileName");
  var fileDurationEl = document.getElementById("fileDuration");
  var recorderStatus = document.getElementById("recorderStatus");
  var recorderTime = document.getElementById("recorderTime");

  // Demander l'accès au microphone
  function startRecording() {
    navigator.mediaDevices.getUserMedia({ audio: true })
      .then(function (stream) {
        recordedChunks = [];
        startTime = Date.now();

        // Créer le MediaRecorder
        recorder = new MediaRecorder(stream, { mimeType: "audio/webm;codecs=opus" });

        recorder.ondataavailable = function (e) {
          if (e.data && e.data.size > 0) {
            recordedChunks.push(e.data);
          }
        };

        recorder.onstop = function () {
          stream.getTracks().forEach(function (track) { track.stop(); });
        };

        // Démarrer l'enregistrement
        recorder.start();
        recordedChunks = [];

        // Mise à jour de l'interface
        startBtn.disabled = true;
        stopBtn.disabled = false;
        recorderStatus.textContent = "Enregistrement en cours...";
        recorderStatus.classList.add("recording");

        // Mise à jour du minuteur
        var timerInterval = setInterval(function () {
          var elapsed = Date.now() - startTime;
          var minutes = Math.floor(elapsed / 60000);
          var seconds = Math.floor((elapsed % 60000) / 1000);
          recorderTime.textContent = (minutes > 0 ? minutes + ":" : "") + (seconds < 10 ? "0" : "") + seconds;
        }, 1000);

        // Arrêter après 60 secondes maximum
        setTimeout(function () {
          recorder.stop();
          clearInterval(timerInterval);
        }, 60000);
      })
      .catch(function (err) {
        console.error("Erreur d'accès au microphone :", err);
        recorderStatus.textContent = "Impossible d'accéder au microphone. Vérifiez les permissions.";
        recorderStatus.classList.add("error");
      });
  }

  // Arrêter l'enregistrement
  function stopRecording() {
    if (recorder && recorder.state !== "inactive") {
      recorder.stop();
    }
  }

  // Télécharger l'enregistrement
  function downloadRecording() {
    if (recordedChunks.length > 0) {
      var blob = new Blob(recordedChunks, { type: "audio/webm" });
      var url = URL.createObjectURL(blob);
      downloadLink.href = url;
      downloadLink.style.display = "block";
      fileNameEl.textContent = "Enregistrement vocal";
      
      // Calculer la durée
      var duration = (Date.now() - startTime) / 1000;
      var minutes = Math.floor(duration / 60);
      var seconds = duration % 60;
      fileDurationEl.textContent = (minutes > 0 ? minutes + " min " : "") + (seconds < 10 ? "0" : "") + seconds + " s";
      
      fileNameEl.classList.add("visible");
      recorderStatus.textContent = "Enregistrement terminé";
      recorderStatus.classList.remove("recording");
      startBtn.disabled = false;
      stopBtn.disabled = true;
      stopBtn.style.display = "none";
      
      clearInterval(timerInterval);
    }
  }

  // Événements
  startBtn.addEventListener("click", function () {
    startRecording();
  });

  stopBtn.addEventListener("click", function () {
    stopRecording();
    downloadRecording();
  });

  downloadLink.addEventListener("click", function () {
    // Le téléchargement est géré par l'attribut download du lien
  });
})();

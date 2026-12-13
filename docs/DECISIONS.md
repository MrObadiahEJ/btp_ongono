# Décisions techniques et limites

Document de décisions pour la première version du site **Cameroun BTP Ongono**.
Date de référence : **12 décembre 2026**. Les décisions ci-dessous décrivent
l'implémentation actuelle ; elles ne valent pas validation commerciale,
juridique ou d'hébergement.

## ADR-001 — Application Flask rendue côté serveur

**Décision.** Utiliser Python 3.12 + Flask 3.1.3 + Jinja2, avec des pages HTML
rendues côté serveur et des formulaires POST classiques.

**Pourquoi.**

- Aucun build frontend ni dépendance Node n'est nécessaire.
- Le site reste léger sur connexion mobile.
- Les formulaires fonctionnent sans JavaScript ; le JS n'ajoute que du confort.
- Une seule base de code pour le public et l'administration.
- Déploiement simple sur un petit serveur ou un hébergement Python économique.

**Alternatives écartées.**

- React/Vue avec API séparée : surdimensionné pour une vitrine et un back-office
  simple ; coût de maintenance plus élevé.
- CMS généraliste : plus lourd à héberger et à adapter au parcours de demande de
  devis/visite.
- Site statique : ne permet pas l'administration, le suivi des demandes ni les
  notifications serveur.

**Conséquences.** Les interactions riches restent limitées ; toute évolution
vers une API ou un frontend séparé demandera un travail dédié.

## ADR-002 — SQLite pour la première version

**Décision.** Stocker les données dans SQLite (`instance/btp_ongono.sqlite3`),
avec le module standard `sqlite3` et des requêtes paramétrées.

**Pourquoi.**

- Aucun serveur de base de données à installer ou à payer.
- Sauvegarde par simple copie du fichier.
- Suffisant pour un faible volume d'écritures : quelques demandes par jour et
  quelques administrateurs.
- Réduit la surface d'exploitation et les coûts récurrents.

**Alternatives écartées.**

- PostgreSQL : recommandé par le cahier des charges comme option, mais ajoute un
  service, des identifiants et une maintenance pour un volume initial faible.
- MySQL/MariaDB : même remarque.

**Conséquences et limites.**

- SQLite gère mal les écritures concurrentes nombreuses ; il faut éviter
  plusieurs processus d'écriture simultanés.
- Le passage à PostgreSQL est à prévoir si le trafic, le nombre
  d'administrateurs ou les besoins de reporting augmentent.
- Le fichier de base et le dossier `instance/` doivent être sauvegardés et
  protégés.

## ADR-003 — CSS et JavaScript natifs, PWA légère

**Décision.** Écrire le CSS et le JavaScript à la main, sans framework. Fournir
un manifeste, des icônes, un service worker et une page hors ligne.

**Pourquoi.**

- Poids minimal et contrôle total du design bleu foncé / orange / gris-blanc.
- Aucun pipeline npm à maintenir.
- Le service worker met en cache les ressources statiques et les pages déjà
  consultées, sans simuler l'envoi de formulaires hors ligne.

**Conséquences.**

- Pas de composants de framework ; les motifs CSS sont centralisés dans
  `app/static/css/style.css`.
- En cas de modification du CSS ou du JS, penser à faire évoluer la version du
  cache du service worker (`VERSION` dans `app/static/js/sw.js`) pour forcer la
  mise à jour chez les visiteurs.
- La PWA n'est pas publiée sur les stores ; elle s'installe depuis le navigateur
  lorsque celui-ci le permet.

## ADR-004 — Authentification par session, CSRF et rôles minimaux

**Décision.**

- Mots de passe hachés avec Werkzeug (`generate_password_hash`, `scrypt` par
  défaut selon la version).
- Sessions Flask signées, cookie `HttpOnly` et `SameSite=Lax`, durée 8 heures.
- Jeton CSRF sur toutes les requêtes POST.
- Limitation de débit en mémoire sur la connexion et les formulaires publics.
- Deux rôles : `admin` et `gestionnaire`.
- Routes d'administration protégées par un décorateur de contrôle d'accès.

**Pourquoi.** La surface d'administration est petite ; ce modèle couvre les
besoins sans annuaire externe ni fournisseur d'identité.

**Limites.**

- La limitation de débit en mémoire est perdue au redémarrage et n'est pas
  partagée entre plusieurs instances. Pour un déploiement multi-processus,
  utiliser un stockage partagé (Redis, proxy) ou une limitation au niveau du
  reverse proxy.
- Pas de double authentification (2FA) dans cette version.
- Pas de récupération de mot de passe par e-mail ; la réinitialisation se fait
  en ligne de commande par un administrateur.

## ADR-005 — Téléversements locaux et contrôlés

**Décision.** Stocker les images dans `instance/uploads/`, servies par la route
`/media/<nom>`. Accepter uniquement JPG, PNG et WebP, vérifier les octets
d'en-tête (signature du fichier), renommer avec un UUID et limiter la requête à
6 Mo.

**Pourquoi.** Éviter un stockage cloud payant et empêcher l'envoi de fichiers
exécutables ou déguisés.

**Limites.**

- Pas de redimensionnement automatique ni de conversion WebP : les images
  doivent être préparées avant téléversement.
- Le dossier `instance/uploads/` doit être sauvegardé.
- Limite appliquée : 5 Mo par image et 6 Mo par requête HTTP.

## ADR-006 — Notifications : journal local, SMTP facultatif

**Décision.** Écrire chaque demande dans `instance/notifications.log`. Si
`SMTP_HOST` est configuré, tenter aussi un envoi e-mail ; en cas d'échec,
journaliser l'erreur sans perdre la demande.

**Pourquoi.** Le site doit fonctionner sans fournisseur e-mail dès le départ,
tout en permettant un envoi réel une fois le compte SMTP fourni.

**Conséquences.**

- Sans SMTP, l'équipe doit consulter l'administration ou le journal.
- Le journal contient des données personnelles : accès restreint et purge à
  définir avec le client.
- Aucune file d'attente ni relance automatique en cas d'échec SMTP.

## ADR-007 — Contenus de démonstration explicitement marqués

**Décision.**

- Les trois réalisations initiales sont marquées `is_demo = 1`, préfixées
  « Exemple — » et affichent un badge « Illustration ».
- Les coordonnées sont des valeurs de travail, visibles comme à confirmer.
- Un bandeau global « Version de démonstration » est affiché tant que
  `SHOW_DEMO_BANNER=1`.
- Les visuels sont des illustrations SVG, pas des photographies de chantier.

**Pourquoi.** Le cahier des charges interdit de présenter des images
d'illustration comme des réalisations réelles et de publier des informations non
confirmées.

**Conséquences.** Avant lancement, remplacer les contenus, obtenir les
autorisations de publication, puis passer `SHOW_DEMO_BANNER=0` et décocher
« Contenu de démonstration » sur les fiches authentiques.

## ADR-008 — Demande de visite, pas réservation

**Décision.** Le formulaire de visite enregistre une préférence de date et de
plage horaire. Aucun calendrier n'est synchronisé et aucun créneau n'est bloqué.
L'interface et les notifications rappellent la confirmation manuelle.

**Pourquoi.** Éviter les conflits de calendrier et le coût d'une intégration
d'agenda dans la première version.

**Conséquences.** L'équipe doit traiter chaque demande manuellement. Les statuts
`Confirmée`, `Refusée` et `À reprogrammer` documentent la suite donnée.

## ADR-009 — SEO technique de base, sans promesse de classement

**Décision.** Fournir titres et descriptions par page, URL lisibles, alternatives
textuelles, Open Graph, `sitemap.xml`, `robots.txt` et exclusion de
`/admin` de l'indexation.

**Limites.** Aucun classement Google n'est garanti. Le référencement dépendra
aussi du domaine, des contenus, des avis et de la concurrence. Aucune campagne
publicitaire n'est incluse.

## ADR-010 — Déploiement non figé

**Décision.** Ne pas imposer dans le code un hébergeur, un domaine ou un
fournisseur SMTP. Le serveur Flask de développement n'est pas destiné à la
production.

**À décider avant mise en ligne.**

- hébergeur et pays d'hébergement ;
- nom de domaine et propriétaire du compte ;
- reverse proxy HTTPS et certificat ;
- serveur WSGI (Gunicorn, Waitress, uWSGI…) et nombre de workers ;
- politique de sauvegarde, fréquence et test de restauration ;
- fournisseur SMTP et adresse de notification ;
- responsable du traitement des demandes et durée de conservation ;
- mentions légales et politique de confidentialité validées.

## ADR-011 — Vitrine statique publiée sur GitHub Pages

**Décision.** Le dossier `docs/` est généré par `build.py` à partir des mêmes
templates Flask. Les pages sont écrites dans une arborescence qui reprend les
routes publiques (`a-propos/index.html`, `services/<slug>/index.html`,
`realisations/<slug>/index.html`, etc.) et toutes les URL internes sont
préfixées avec l'URL publique du site
(`https://mrobadiahej.github.io/btp_ongono/`).

**Pourquoi.**

- GitHub Pages sert le projet dans un sous-dossier, pas à la racine du domaine :
  un lien `/services` pointerait vers `https://mrobadiahej.github.io/services`.
- Les URL lisibles prévues par l'ADR-009 sont conservées en ligne.
- Le CSS, le JavaScript, les icônes, le manifeste PWA et le service worker
  restent servis depuis le sous-dossier.
- Aucun serveur ni pipeline Node n'est nécessaire pour la vitrine.

**Conséquences et limites.**

- La vitrine statique ne peut pas exécuter l'administration, les formulaires
  POST ni les notifications serveur. Les demandes de devis et de visite sont
  préparées dans WhatsApp depuis le navigateur ; l'application Flask reste la
  référence pour l'envoi et le suivi réels.
- Le service worker et le manifeste déduisent leur portée du sous-dossier afin
  de fonctionner aussi bien à la racine qu'en sous-chemin.
- Les fichiers CSS et JavaScript sont appelés avec un paramètre de version
  (`?v=7`) : les visiteurs qui ont déjà chargé le site ne restent pas bloqués
  sur une ancienne feuille de style ou un ancien script mis en cache.
- Les animations de révélation ne masquent le contenu que lorsque la classe
  `reveal-ready` est posée par le JavaScript : si un ancien script est encore
  en cache, le texte reste lisible.
- Les anciennes URL plates encore présentes dans des favoris ou des pages en
  cache (`/a-propos.html`, `/service-gros-oeuvre.html`, …) sont redirigées vers
  les nouvelles routes par la page `404.html`.
- Après une modification du CSS ou du JavaScript, incrémenter `VERSION` dans
  `app/static/js/sw.js` et le paramètre `?v=` dans `app/templates/base.html`,
  puis relancer :

  ```bash
  python build.py --base-url "https://mrobadiahej.github.io/btp_ongono"
  ```

## Hors périmètre assumé

- Comptes clients publics et espace client.
- Paiement en ligne.
- Réservation en temps réel ou synchronisation d'agenda.
- Applications natives Android/iOS.
- CRM avancé, facturation, comptabilité, paie, stocks.
- Signature électronique.
- API WhatsApp Business, SMS automatiques.
- Synchronisation différée des formulaires hors ligne.
- Témoignages et actualités : non activés faute de contenus authentiques.

Toute demande sortant de ce périmètre doit faire l'objet d'une analyse, d'un
estimatif et d'une validation écrite séparés.

## Risques ouverts

| Risque | Réponse actuelle |
|---|---|
| Contenus non validés publiés par erreur | Bandeau de démonstration, badges « Illustration », checklist de validation. |
| Perte de données | Sauvegardes à mettre en place et à tester ; aucune garantie sans procédure exploitée. |
| Spam de formulaires | Honeypot, validation serveur, limitation de débit ; à compléter par le proxy si nécessaire. |
| Plusieurs administrateurs simultanés | SQLite et limitation en mémoire à revoir ; migration PostgreSQL/Redis possible. |
| Images trop lourdes | Limite de requête 6 Mo et consigne de préparation des images. |
| Conformité données personnelles | Textes à valider ; journal et base à purger selon la politique retenue. |

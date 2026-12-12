# Checklist de validation des contenus

Cette checklist doit être remplie **avant la mise en production**. Les éléments
de démonstration sont volontairement visibles ou marqués : ils ne doivent pas
être publiés comme des informations ou des réalisations authentiques.

Légende : `☐` à faire · `☑` validé · `N/A` sans objet.

## 1. Identité de l'entreprise

| Élément | Valeur actuelle | Action | Validé |
|---|---|---|---|
| Nom | Cameroun BTP Ongono | Confirmer la dénomination officielle exacte. | ☐ |
| Slogan | « Construire durable, livrer fiable. » | Confirmer. | ☐ |
| Logo | Logo provisoire « CB » | Remplacer par le logo officiel si disponible. | ☐ |
| Forme juridique, capital, RCCM, NIU | Non renseignés | Compléter les mentions légales. | ☐ |
| Responsable de publication | « représentant légal à préciser » | Nommer la personne. | ☐ |
| Crédit « Réalisation : MC LIVE TECH — Yaoundé » | Affiché en pied de page | Confirmer ou retirer. | ☐ |

## 2. Coordonnées et actions de contact

À modifier dans **Administration → Paramètres** (et vérifier sur le site public).

| Élément | Valeur de travail actuelle | Action | Validé |
|---|---|---|---|
| Téléphone | `+237 6 90 00 00 00` | Remplacer par le numéro réel. | ☐ |
| WhatsApp | `237690000000` | Remplacer et tester le lien `wa.me`. | ☐ |
| Message WhatsApp prérempli | Demande d'information générique | Valider le texte. | ☐ |
| E-mail | `contact@btp-ongono.cm` | Remplacer par la boîte réellement surveillée. | ☐ |
| Adresse | « Yaoundé, Cameroun — adresse exacte à confirmer » | Renseigner l'adresse exacte. | ☐ |
| Horaires | Lun.–ven. 8h–17h, sam. 8h–12h | Confirmer. | ☐ |
| Lien carte | Recherche Google Maps « Yaoundé » | Remplacer par la localisation exacte. | ☐ |
| E-mail de notification | `contact@btp-ongono.cm` | Renseigner la boîte de réception des demandes. | ☐ |

Tester sur un téléphone : appel, WhatsApp, e-mail et ouverture de la carte.

## 3. Page « À propos »

À modifier dans **Administration → Paramètres**, puis vérifier la page
`/a-propos`.

- ☐ **Histoire** : remplacer le texte de travail et retirer la mention
  « contenu de travail ».
- ☐ **Mission** : valider ou réécrire.
- ☐ **Valeurs** : valider la liste (rigueur, transparence, normes, sécurité,
  proximité).
- ☐ **Équipe** : supprimer ou compléter les noms, fonctions et photos ; ne pas
  publier de personnes sans accord.
- ☐ **Zones d'intervention** : confirmer « Yaoundé et environs · autres régions
  sur étude ».
- ☐ Vérifier qu'aucun chiffre clé, référence ou certificat non prouvé n'est
  affiché.

## 4. Services

Cinq services sont préremplis à partir du cahier des charges. Pour chacun,
vérifier : titre, catégorie, description courte, description détaillée,
prestations, image, ordre et publication.

- ☐ Gros œuvre
- ☐ Second œuvre
- ☐ Travaux publics et VRD
- ☐ Rénovation et finitions
- ☐ Études, plans et devis

Contrôles supplémentaires :

- ☐ Aucun prix n'est affiché sans fourchette fiable validée.
- ☐ Les descriptions ne promettent pas de délai ou de garantie non confirmés.
- ☐ Les images de service sont bien des illustrations, pas des photos de
  chantier présentées comme réelles.
- ☐ Les slugs d'URL sont stables et lisibles.
- ☐ Les services non proposés sont dépublies ou supprimés.

## 5. Réalisations / portfolio

Les trois fiches actuelles sont des **exemples de démonstration** :

1. Exemple — Immeuble résidentiel R+2 (Yaoundé)
2. Exemple — Voirie et assainissement (Région du Centre)
3. Exemple — Réhabilitation d'un local commercial (Douala)

Pour chaque réalisation réelle fournie par le client :

- ☐ Titre exact.
- ☐ Catégorie, lieu et période validés.
- ☐ État réel (terminé / en cours).
- ☐ Description factuelle, sans invention.
- ☐ Photographies fournies par le client.
- ☐ **Autorisation écrite de publication** des photos et références.
- ☐ Accord des personnes éventuellement reconnaissables.
- ☐ Décocher « Contenu de démonstration ».
- ☐ Publier la fiche.
- ☐ Supprimer ou dépublier les fiches « Exemple — » restantes.

> Ne jamais publier une illustration, une image générée ou une photo trouvée en
> ligne comme s'il s'agissait d'un chantier exécuté par l'entreprise.

## 6. Mentions légales et confidentialité

Fichiers : `app/templates/public/legal.html` et
`app/templates/public/privacy.html`. Les textes actuels sont des bases de
travail à faire relire.

- ☐ Identité complète de l'éditeur (forme juridique, capital, RCCM, NIU,
  adresse).
- ☐ Responsable de publication nommé.
- ☐ Hébergeur, adresse et contact renseignés après choix de l'hébergement.
- ☐ Propriété intellectuelle et crédits photo validés.
- ☐ Finalité, base légale et destinataires des données validés.
- ☐ Durée de conservation précisée (par exemple 24 mois après le dernier
  contact) et appliquée.
- ☐ Procédure d'exercice des droits (accès, rectification, suppression)
  opérationnelle.
- ☐ Mention des cookies strictement nécessaires et du cache PWA exacte.
- ☐ Conformité aux règles camerounaises applicables vérifiée par le client ou
  son conseil.
- ☐ Date de dernière mise à jour renseignée dans les paramètres.

## 7. SEO et partage

- ☐ Description SEO validée dans **Paramètres**.
- ☐ Titres et descriptions des pages pertinents.
- ☐ URL du site (`SITE_URL`) renseignée avec le domaine HTTPS définitif.
- ☐ `sitemap.xml` et `robots.txt` accessibles et corrects.
- ☐ Image de partage `og-cover.png` validée (logo et texte).
- ☐ Aucune promesse de classement Google dans les contenus.
- ☐ Domaine et propriété du compte confirmés.

## 8. Sécurité et exploitation

- ☐ Mot de passe administrateur par défaut changé.
- ☐ Comptes nominatifs créés ; comptes inutiles supprimés.
- ☐ `SECRET_KEY` défini explicitement et sauvegardé.
- ☐ `SESSION_COOKIE_SECURE=1` activé derrière HTTPS.
- ☐ `SHOW_DEMO_BANNER=0` après validation des contenus.
- ☐ SMTP configuré **ou** procédure de consultation du journal validée.
- ☐ Sauvegarde de la base, de `instance/uploads/` et de
  `instance/secret_key` planifiée.
- ☐ **Restauration testée** dans un environnement contrôlé.
- ☐ Serveur WSGI de production et reverse proxy HTTPS en place.
- ☐ Accès `/admin` interdit aux robots et protégé.
- ☐ Journaux serveur consultés, sans données personnelles exposées.

## 9. Vérifications fonctionnelles finales

- ☐ Page d'accueil, à propos, services, portfolio, contact et pages légales
  s'affichent sur mobile et ordinateur.
- ☐ Aucun débordement horizontal involontaire.
- ☐ Menu mobile utilisable au clavier et au toucher.
- ☐ Demande de devis valide : enregistrée, référence affichée, visible en
  administration.
- ☐ Demande invalide : messages d'erreur clairs, aucune confirmation mensongère.
- ☐ Demande de visite : mention « en attente de confirmation » visible.
- ☐ Visite confirmée uniquement après contact réel.
- ☐ Service publié visible ; service dépublié absent du site et du sitemap.
- ☐ Réalisation publiée visible ; fiche de démonstration correctement badgée.
- ☐ Téléversement d'une image JPG/PNG/WebP valide.
- ☐ Rejet d'un fichier non image ou trop volumineux.
- ☐ Déconnexion et expiration de session.
- ☐ Accès à `/admin/demandes` refusé sans connexion.
- ☐ Page hors ligne et installation PWA testées sur au moins un navigateur.
- ☐ Test `pytest` réussi.

## 10. Validation finale

| Rôle | Nom | Date | Signature / accord |
|---|---|---|---|
| Représentant Cameroun BTP Ongono | | | |
| Responsable contenu | | | |
| Responsable technique MC LIVE TECH | | | |

Après signature :

- ☐ Passer `SHOW_DEMO_BANNER=0`.
- ☐ Retirer les fiches de démonstration.
- ☐ Archiver cette checklist avec la preuve des autorisations de publication.
- ☐ Planifier la revue des contenus et des sauvegardes.

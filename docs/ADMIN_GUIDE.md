# Guide d'administration

Ce guide s'adresse aux personnes autorisées de **Cameroun BTP Ongono** chargées
de mettre à jour le site et de traiter les demandes reçues.

## 1. Se connecter

1. Ouvrir `https://VOTRE-DOMAINE/admin/login` (en local :
   <http://127.0.0.1:5000/admin/login>).
2. Saisir l'e-mail et le mot de passe du compte.
3. Cliquer sur **Se connecter**.

Le compte initial créé au premier démarrage dépend de la configuration :

- e-mail par défaut : `admin@btp-ongono.cm` ;
- mot de passe par défaut : `Ongono2026!`.

> **À faire avant la mise en ligne :** se connecter et changer le mot de passe
> via **Mot de passe**. Ne jamais conserver le mot de passe de démonstration.

Après 8 heures, la session expire et il faut se reconnecter. Le bouton
**Déconnexion** se trouve en bas du menu latéral.

## 2. Rôles

| Rôle | Accès |
|---|---|
| **Administrateur** (`admin`) | Tout : demandes, services, réalisations, paramètres, comptes. |
| **Gestionnaire contenu / commercial** (`gestionnaire`) | Demandes, services, réalisations, changement de son mot de passe. Pas d'accès aux paramètres du site. |

Les comptes supplémentaires se créent en ligne de commande, sur le serveur :

```bash
.venv/bin/flask --app app create-user \
  --name "Prénom Nom" --email personne@exemple.cm --role gestionnaire
```

Pour réinitialiser un mot de passe sans accès à la session :

```bash
.venv/bin/flask --app app reset-password --email personne@exemple.cm
```

## 3. Tableau de bord

Le tableau de bord affiche :

- le nombre de nouvelles demandes de devis ;
- le nombre de demandes ouvertes ;
- les visites à traiter ;
- le nombre de services et réalisations publiés ;
- les dernières demandes et l'activité récente.

Les liens **Tout voir** ouvrent la liste correspondante.

## 4. Traiter les demandes de devis

Menu **Demandes de devis**.

- La recherche porte sur la référence, le nom, le téléphone et la ville.
- Les filtres permettent de restreindre par statut et par service.
- La liste affiche la référence, le prospect, la ville, le service, la date et
  le statut.
- Cliquer sur la flèche pour ouvrir la fiche complète.

Sur la fiche :

1. Lire les coordonnées et la description du projet.
2. Contacter le prospect par téléphone, WhatsApp ou e-mail.
3. Mettre à jour le **statut** :
   - **Nouveau** : demande reçue, pas encore traitée ;
   - **En cours** : prise de contact ou étude engagée ;
   - **Traité** : réponse ou devis envoyé ;
   - **Clos** : dossier terminé ou sans suite.
4. Ajouter une **note interne** si nécessaire (visible uniquement dans
   l'administration).
5. Cliquer sur **Enregistrer**.

Les coordonnées des prospects sont confidentielles. Elles ne doivent pas être
copiées vers des outils non autorisés ni transmises à des tiers.

## 5. Traiter les demandes de visite

Menu **Demandes de visite**.

Une demande de visite est **une préférence de date, pas une réservation**. Le
site ne bloque aucun créneau et ne promet pas que la date est disponible.

Statuts disponibles :

| Statut | Signification |
|---|---|
| **En attente** | Demande reçue, à traiter. |
| **Confirmée** | Créneau accepté et confirmé au visiteur par l'entreprise. |
| **Refusée** | Demande déclinée. |
| **À reprogrammer** | Un autre créneau doit être proposé. |

Procédure recommandée :

1. Vérifier la disponibilité réelle de l'équipe.
2. Contacter le visiteur pour confirmer ou proposer un autre créneau.
3. Mettre à jour le statut et ajouter une note interne.
4. Enregistrer.

Ne jamais marquer une visite **Confirmée** avant d'avoir réellement obtenu
l'accord du visiteur et validé la disponibilité interne.

## 6. Gérer les services

Menu **Services**.

- **Nouveau service** : crée une fiche.
- **Modifier** : met à jour le contenu.
- **Publier / Dépublier** : rend la fiche visible ou invisible sur le site.
- **Supprimer** : retire définitivement la fiche après confirmation.

Champs principaux :

- **Titre** et **catégorie** (obligatoires) ;
- **slug** : partie de l'URL (`/services/mon-slug`). Laisser vide pour le
  générer depuis le titre ; le modifier change l'URL publique ;
- **description courte** : affichée sur les cartes et les listes ;
- **description détaillée** : paragraphes séparés par une ligne vide ;
- **prestations associées** : une ligne par prestation ;
- **ordre d'affichage** : nombre croissant ;
- **image** : téléversement JPG/PNG/WebP ou chemin/URL existant ;
- **publier ce service**.

Une fiche dépubliée disparaît du site public, du sitemap et du formulaire de
devis, mais reste dans l'administration.

## 7. Gérer les réalisations

Menu **Réalisations**.

Les champs sont proches de ceux des services, avec en plus :

- **localisation** et **période** ;
- **état du projet** : Terminé ou En cours ;
- **contenu de démonstration** : affiche le badge « Illustration » sur le site.

Règles de publication :

- Ne publier que des photos dont l'entreprise détient les droits.
- Ne jamais présenter une illustration comme un chantier réalisé.
- Décocher **Contenu de démonstration** uniquement après remplacement par une
  réalisation authentique, avec l'accord du client.
- Une réalisation dépubliée disparaît du portfolio public et du sitemap.

## 8. Paramètres du site

Menu **Paramètres** (administrateur uniquement).

Les valeurs modifiables comprennent notamment :

- nom de l'entreprise et slogan ;
- téléphone, numéro WhatsApp, message WhatsApp prérempli ;
- e-mail, adresse, horaires ;
- lien cartographique et libellé du bouton ;
- e-mail de notification des demandes ;
- textes « À propos » : histoire, mission, valeurs, équipe, zones ;
- description SEO ;
- liens Facebook et LinkedIn ;
- date de mise à jour des pages légales.

Après modification, vérifier le rendu sur le site public, en particulier les
liens `tel:`, `wa.me`, `mailto:` et la carte.

Les pages **Mentions légales** et **Confidentialité** contiennent des textes de
travail. Elles doivent être relues et validées par le client avant lancement.

## 9. Changer son mot de passe

Menu **Mot de passe** :

1. saisir le mot de passe actuel ;
2. saisir le nouveau mot de passe (8 caractères minimum) ;
3. confirmer ;
4. enregistrer.

Utiliser un mot de passe unique, long et stocké dans un gestionnaire de mots de
passe. Ne pas partager les comptes entre plusieurs personnes.

## 10. Notifications des nouvelles demandes

Chaque demande est :

1. enregistrée dans la base et visible dans l'administration ;
2. écrite dans `instance/notifications.log` ;
3. envoyée par e-mail **si** SMTP est configuré.

Sans configuration SMTP, il faut consulter régulièrement l'administration ou le
journal. Le journal contient des données personnelles : il doit être protégé et
purgé selon la politique de conservation retenue.

Pour activer SMTP, renseigner dans `.env` :

```dotenv
SMTP_HOST=smtp.exemple.cm
SMTP_PORT=587
SMTP_USER=...
SMTP_PASSWORD=...
SMTP_USE_TLS=1
SMTP_FROM=site@btp-ongono.cm
NOTIFY_EMAIL=contact@btp-ongono.cm
```

Puis redémarrer l'application. En cas d'échec SMTP, l'erreur est journalisée et
la demande reste enregistrée.

## 11. Bonnes pratiques et sécurité

- Ne jamais communiquer le mot de passe administrateur par e-mail ou WhatsApp.
- Se déconnecter après utilisation sur un appareil partagé.
- Ne pas installer d'extension de navigateur non fiable sur le poste utilisé.
- Sauvegarder régulièrement `instance/btp_ongono.sqlite3`,
  `instance/uploads/` et `instance/secret_key`.
- Tester la restauration des sauvegardes, pas seulement leur création.
- Limiter le nombre de comptes administrateurs au strict nécessaire.
- Signaler immédiatement toute activité suspecte ou perte d'appareil.

## 12. En cas de problème

| Symptôme | Piste |
|---|---|
| Connexion refusée | Vérifier l'e-mail, le mot de passe et les majuscules. Après plusieurs essais, patienter quelques minutes (limitation de débit). |
| Session perdue | Se reconnecter ; la session dure 8 heures. |
| Demande absente de l'administration | Vérifier les filtres, puis le journal `instance/notifications.log`. |
| E-mail non reçu | Vérifier la configuration SMTP et le dossier indésirable. |
| Image refusée | Format JPG/PNG/WebP, contenu réellement image, taille raisonnable (moins de 5 Mo). |
| Page publique introuvable après modification | Vérifier que la fiche est publiée et que le slug est correct. |
| Erreur 500 | Consulter les journaux du serveur ; ne pas exposer les détails au public. |

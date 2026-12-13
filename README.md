# Cameroun BTP Ongono — site vitrine & PWA

Site web responsive en français pour **Cameroun BTP Ongono** : présentation de
l'entreprise, services, réalisations, demande de devis, demande de visite de
chantier, contact direct et espace d'administration protégé.

> **État du dépôt : version de démonstration.** Les coordonnées, certains textes
> et les trois réalisations sont des contenus de travail à valider par le client.
> Le bandeau « Version de démonstration » est affiché tant que
> `SHOW_DEMO_BANNER=1`. Voir [`docs/CONTENT_CHECKLIST.md`](docs/CONTENT_CHECKLIST.md).

## Fonctionnalités

**Public**

- Accueil, à propos, catalogue de services, portfolio filtrable, contact.
- Fiches service et réalisation avec URL lisibles.
- Formulaire de demande de devis : validation serveur, référence, confirmation
  uniquement après enregistrement.
- Formulaire de demande de visite : **demande de créneau, pas une réservation**.
  L'entreprise confirme, refuse ou propose un autre créneau manuellement.
- Actions téléphone, WhatsApp, e-mail et lien cartographique.
- Pages mentions légales et confidentialité (contenus à valider).
- SEO de base : titres, descriptions, Open Graph, `sitemap.xml`, `robots.txt`.
- PWA installable : manifeste, icônes, service worker et page hors ligne.
- Design bleu foncé / orange / gris-blanc, responsive mobile d'abord.

**Administration**

- Connexion protégée, sessions signées, jetons CSRF, limitation de débit.
- Deux rôles : `admin` (tous droits) et `gestionnaire` (contenus et demandes).
- Tableau de bord, recherche et filtres sur les demandes.
- Gestion des services et réalisations : création, modification, publication,
  suppression, image facultative.
- Suivi des devis : statuts `nouveau`, `en_cours`, `traite`, `clos` et note interne.
- Suivi des visites : statuts `en_attente`, `confirmee`, `refusee`,
  `a_reprogrammer` et note interne.
- Paramètres du site : coordonnées, carte, horaires, textes « À propos », SEO,
  réseaux sociaux.
- Changement de mot de passe et création de comptes en ligne de commande.

**Hors périmètre de cette version** : comptes clients publics, paiement en ligne,
réservation en temps réel, application native, CRM avancé, synchronisation
différée des formulaires hors ligne.

## Pile technique

- Python 3.10+ (testé avec **Python 3.12**)
- Flask 3.1.3, Jinja2
- SQLite via la bibliothèque standard (`sqlite3`)
- HTML, CSS et JavaScript natifs, sans framework frontend ni build Node
- Pytest pour les tests
- Pillow uniquement pour générer les icônes et l'image de partage

Aucun service externe n'est requis pour démarrer. Les notifications sont
journalisées localement ; l'envoi SMTP est facultatif.

## Démarrage rapide

```bash
cd /chemin/vers/btp_ongono

python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

cp .env.example .env
# Éditez .env : mot de passe administrateur, URL publique, etc.

./run.sh
```

Le site est alors disponible sur <http://127.0.0.1:5000>.

Au premier démarrage, l'application crée automatiquement :

- `instance/btp_ongono.sqlite3` — base de données ;
- `instance/secret_key` — clé de session persistante ;
- `instance/uploads/` — images téléversées ;
- `instance/notifications.log` — journal des demandes.

### Compte administrateur initial

Avec la configuration par défaut :

- **E-mail :** `admin@btp-ongono.cm`
- **Mot de passe :** `Ongono2026!`

> Changez ce mot de passe **avant toute mise en ligne** via
> `/admin/mot-de-passe`, ou définissez `ADMIN_PASSWORD` dans `.env` **avant** la
> première initialisation de la base.

Pour réinitialiser un mot de passe oublié :

```bash
.venv/bin/flask --app app reset-password --email admin@btp-ongono.cm
```

Pour créer un second compte :

```bash
.venv/bin/flask --app app create-user --name "Prénom Nom" \
  --email gestion@btp-ongono.cm --role gestionnaire
```

## Configuration

`run.sh` charge automatiquement le fichier `.env`. Si vous lancez Flask
directement, exportez les variables vous-même.

| Variable | Défaut | Rôle |
|---|---|---|
| `SECRET_KEY` | générée dans `instance/secret_key` | Signature des sessions. À fixer explicitement en production. |
| `DATABASE_PATH` | `instance/btp_ongono.sqlite3` | Chemin de la base SQLite. |
| `UPLOAD_FOLDER` | `instance/uploads` | Stockage local des images. |
| `ADMIN_PASSWORD` | `Ongono2026!` | Mot de passe du compte initial, utilisé seulement à la création. |
| `SEED_ADMIN_EMAIL` | `admin@btp-ongono.cm` | E-mail du compte initial. |
| `SEED_ADMIN_NAME` | `Administrateur` | Nom du compte initial. |
| `SHOW_DEMO_BANNER` | `1` | Affiche le bandeau de démonstration sur le site public. |
| `SESSION_COOKIE_SECURE` | `0` | Passer à `1` derrière HTTPS. |
| `SITE_URL` | vide | URL canonique utilisée dans le sitemap et les notifications. |
| `NOTIFY_EMAIL` | `contact@btp-ongono.cm` | Destinataire des notifications. |
| `SMTP_HOST` | vide | Active l'envoi SMTP si renseigné. |
| `SMTP_PORT` | `587` | Port SMTP. |
| `SMTP_USER` / `SMTP_PASSWORD` | vide | Identifiants SMTP. |
| `SMTP_USE_TLS` | `1` | STARTTLS. |
| `SMTP_FROM` | `site@btp-ongono.cm` | Expéditeur des e-mails. |
| `HOST` / `PORT` | `127.0.0.1` / `5000` | Adresse d'écoute de `run.sh`. |

## Tests

```bash
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m pytest
```

La suite couvre les routes publiques, la validation des formulaires, les
confirmations, l'authentification, le contrôle d'accès, le CSRF et les
opérations d'administration. Dernier résultat local : **20 tests réussis**.

Pour des tests manuels :

```bash
.venv/bin/python -m pytest -v
curl http://127.0.0.1:5000/sante
```

## Structure du projet

```text
.
├── app/
│   ├── __init__.py          # fabrique Flask, filtres, erreurs, CLI
│   ├── admin.py             # routes d'administration
│   ├── public.py            # routes publiques, SEO, PWA, santé
│   ├── config.py            # configuration par variables d'environnement
│   ├── constants.py         # statuts, catégories, créneaux, budgets
│   ├── db.py                # accès SQLite, initialisation, journal
│   ├── schema.sql           # schéma de la base
│   ├── seed_data.py         # contenus de départ et exemples marqués
│   ├── security.py          # CSRF, sessions, rôles, limitation de débit
│   ├── validators.py        # validation serveur des formulaires
│   ├── notifications.py     # journal local / SMTP facultatif
│   ├── static/              # CSS, JS, SVG, icônes, manifeste, service worker
│   └── templates/           # gabarits publics et admin
├── docs/                    # book, guides et checklists
├── instance/                # données locales (ignoré par Git)
├── tests/                   # tests Pytest
├── tools/                   # génération des icônes de marque
├── .env.example
├── requirements.txt
├── requirements-dev.txt
└── run.sh
```

## Mise en production

Cette application est prête à être exécutée localement, mais **le déploiement
public reste à faire et doit être validé**. Avant mise en ligne :

1. Remplacer toutes les coordonnées, textes et images de démonstration
   (checklist fournie).
2. Définir un `SECRET_KEY` long et aléatoire, et un mot de passe administrateur
   robuste.
3. Passer `SHOW_DEMO_BANNER=0`, `SESSION_COOKIE_SECURE=1` et renseigner
   `SITE_URL` avec l'URL HTTPS définitive.
4. Servir l'application avec un serveur WSGI de production (Gunicorn, Waitress
   ou équivalent) derrière un reverse proxy HTTPS (Nginx, Caddy…). Le serveur
   Flask intégré ne doit pas être exposé en production.
5. Configurer SMTP ou surveiller `instance/notifications.log`.
6. Sauvegarder la base, `instance/secret_key` et `instance/uploads/`, puis
   **tester une restauration**.
7. Faire relire les mentions légales et la politique de confidentialité,
   notamment au regard des règles camerounaises applicables aux données
   personnelles.

SQLite convient à un trafic modéré avec peu d'écritures. Pour plusieurs
administrateurs simultanés ou un trafic important, prévoir une migration vers
PostgreSQL.

Un guide de déploiement complet (VPS Ubuntu, Caddy, Gunicorn, systemd,
sauvegardes, mises à jour) est fourni dans
[`deploy/DEPLOIEMENT.md`](deploy/DEPLOIEMENT.md). Les dépendances de production
s'installent avec `pip install -r requirements-prod.txt`.

## Documentation

- [`docs/PROJECT_BOOK.md`](docs/PROJECT_BOOK.md) — book de projet et cahier des charges.
- [`docs/ADMIN_GUIDE.md`](docs/ADMIN_GUIDE.md) — guide d'utilisation de l'administration.
- [`docs/DECISIONS.md`](docs/DECISIONS.md) — décisions techniques et limites.
- [`docs/CONTENT_CHECKLIST.md`](docs/CONTENT_CHECKLIST.md) — contenus à valider avant lancement.

## Mentions

Projet réalisé pour **Cameroun BTP Ongono**. Intégration : **MC LIVE TECH —
Yaoundé**. Les illustrations SVG et les fiches « Exemple — » sont des contenus
de démonstration et ne représentent pas des chantiers exécutés par l'entreprise.

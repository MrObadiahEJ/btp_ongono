# Déploiement de l'application complète — btp-ongono.com

Guide opérationnel pour le scénario choisi : **application Flask complète sur VPS OVH + domaine .com**.

## 1. Prérequis

- Domaine `btp-ongono.com` (ou autre) chez un registrar ;
- VPS OVH-1 (2 vCores, 4 Go RAM, 40 Go NVMe), Ubuntu 24.04 LTS ;
- une adresse e-mail `contact@` pour les notifications (facultatif) ;
- accès SSH root au VPS.

Le chiffrage détaillé est tenu dans un document interne non versionné.

## 2. Achats à faire

1. **Domaine .com** chez OVH : `btp-ongono.com`.
2. **VPS-1** OVH, image **Ubuntu 24.04 LTS**, datacenter en Europe (Gravelines ou Roubaix).
3. **E-mail** : OVH E-mail Starter sur `contact@btp-ongono.com`
   (ou Zoho Mail gratuit, 5 boîtes).
4. Une carte Visa/Mastercard acceptée par OVH.

## 3. DNS

Dans la zone DNS OVH de `btp-ongono.com` :

| Type | Nom | Cible | TTL |
|---|---|---|---|
| A | `@` | IP publique du VPS | 300 |
| A | `www` | IP publique du VPS | 300 |

Caddy obtient automatiquement le certificat SSL dès que les ports 80 et 443 sont accessibles.
La propagation DNS peut prendre de quelques minutes à quelques heures.

## 4. Préparation du serveur

Se connecter en SSH :

```bash
ssh root@IP_DU_VPS
```

Mises à jour et paquets :

```bash
apt update && apt upgrade -y
apt install -y python3-venv python3-pip sqlite3 git ufw curl \
  debian-keyring debian-archive-keyring apt-transport-https
```

Pare-feu :

```bash
ufw allow OpenSSH
ufw allow 80,443/tcp
ufw --force enable
```

Créer un compte système dédié :

```bash
adduser --system --group --home /srv/btp_ongono --shell /usr/sbin/nologin btp
```

Récupérer le code :

```bash
sudo -u btp git clone https://github.com/mrobadiahej/btp_ongono.git /srv/btp_ongono
```

Caddy (dépôt officiel) :

```bash
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' \
  | gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' \
  > /etc/apt/sources.list.d/caddy-stable.list
apt update && apt install -y caddy
```

## 5. Application et dépendances

```bash
sudo -u btp python3 -m venv /srv/btp_ongono/.venv
sudo -u btp /srv/btp_ongono/.venv/bin/pip install -U pip
sudo -u btp /srv/btp_ongono/.venv/bin/pip install -r /srv/btp_ongono/requirements-prod.txt
```

Configuration :

```bash
sudo -u btp cp /srv/btp_ongono/deploy/btp-ongono.env.example /srv/btp_ongono/.env
sudo -u btp python3 -c "import secrets; print(secrets.token_hex(32))"
sudo -u btp nano /srv/btp_ongono/.env
sudo chmod 600 /srv/btp_ongono/.env
```

Renseigner impérativement :

- `SECRET_KEY` : la valeur générée ci-dessus ;
- `ADMIN_PASSWORD` : mot de passe long et unique (créé au premier démarrage) ;
- `SMTP_PASSWORD` : mot de passe de la boîte `contact@` ;
- `SITE_URL=https://btp-ongono.com` ;
- `SHOW_DEMO_BANNER=0`, `SESSION_COOKIE_SECURE=1`, `TRUST_PROXY=1`.

> Le compte administrateur est créé automatiquement au premier démarrage avec
> `SEED_ADMIN_EMAIL` et `ADMIN_PASSWORD`. Définir ces valeurs **avant** de lancer le service.

## 6. Service Gunicorn

```bash
cp /srv/btp_ongono/deploy/btp-ongono.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now btp-ongono
systemctl status btp-ongono --no-pager
curl -I http://127.0.0.1:8000/sante
```

La commande utilise **1 worker et 4 threads** : la limitation de débit en mémoire de
l'application reste cohérente, ce qui suffit largement pour ce trafic.

## 7. Reverse proxy HTTPS

```bash
cp /srv/btp_ongono/deploy/Caddyfile /etc/caddy/Caddyfile
systemctl reload caddy
```

Vérifier :

```bash
curl -I https://btp-ongono.com/sante
```

Le certificat est renouvelé automatiquement par Caddy.

## 8. Première connexion et vérifications

1. Ouvrir `https://btp-ongono.com/admin/login`.
2. Se connecter avec `contact@btp-ongono.com` et `ADMIN_PASSWORD`.
3. Changer immédiatement le mot de passe via **Mot de passe**.
4. Envoyer un devis de test : il doit apparaître dans l'administration et dans
   `instance/notifications.log` (et par e-mail si le SMTP est configuré).
5. Vérifier `https://btp-ongono.com/sitemap.xml`, `/robots.txt` et `/sw.js`.
6. Vérifier que `http://` redirige bien vers `https://`, et `www` vers le domaine principal.

## 9. Sauvegardes

```bash
cp /srv/btp_ongono/deploy/backup.sh /usr/local/bin/btp-backup
chmod 750 /usr/local/bin/btp-backup
/usr/local/bin/btp-backup
```

Cron quotidien à 2 h 15 :

```bash
crontab -e
```

```cron
15 2 * * * /usr/local/bin/btp-backup >> /var/log/btp-backup.log 2>&1
```

Les archives sont conservées 14 jours dans `/var/backups/btp-ongono`.
Copier régulièrement ce dossier hors du serveur (ordinateur ou stockage objet).

## 10. Mises à jour

```bash
sudo -u btp git -C /srv/btp_ongono pull
sudo -u btp /srv/btp_ongono/.venv/bin/pip install -r /srv/btp_ongono/requirements-prod.txt
sudo systemctl restart btp-ongono
```

## 11. Après la mise en ligne

Le site statique GitHub Pages reste accessible à l'adresse
`https://mrobadiahej.github.io/btp_ongono/` et expose encore des documents internes
(guide d'administration, book de projet, décisions, checklist de contenu). Pour que le
client ne voie que son site :

1. Vérifier que le domaine fonctionne ;
2. désactiver GitHub Pages (Settings → Pages → Source : None) ;
3. retirer les documents internes du dossier `docs/` et de la page `docs/admin/` ;
4. supprimer ou déplacer ces documents dans un dossier non publié.

## 12. Dépannage

| Symptôme | Vérification |
|---|---|
| 502 Bad Gateway | `systemctl status btp-ongono` ; le service écoute-t-il sur `127.0.0.1:8000` ? |
| Certificat absent | DNS propagé ? ports 80/443 ouverts ? `journalctl -u caddy -n 50` |
| Connexion admin refusée | e-mail exact, mot de passe défini avant le premier démarrage |
| Devis non reçu par e-mail | `instance/notifications.log`, identifiants SMTP, port 587 |
| Images absentes | droits sur `instance/uploads` (`chown -R btp:btp`) |
| Erreur 500 | `journalctl -u btp-ongono -n 100` |

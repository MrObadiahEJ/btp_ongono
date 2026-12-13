#!/usr/bin/env bash
# Sauvegarde quotidienne de la base, des images et des secrets.
# Installation : sudo cp deploy/backup.sh /usr/local/bin/btp-backup && sudo chmod 750 /usr/local/bin/btp-backup
# Cron : 15 2 * * * /usr/local/bin/btp-backup >> /var/log/btp-backup.log 2>&1
set -euo pipefail

APP_DIR="${APP_DIR:-/srv/btp_ongono}"
DEST="${DEST:-/var/backups/btp-ongono}"
KEEP_DAYS="${KEEP_DAYS:-14}"

umask 077
mkdir -p "$DEST"

stamp="$(date -u +%Y%m%dT%H%M%SZ)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

# Copie cohérente de SQLite (évite une base à moitié écrite).
if [ -f "$APP_DIR/instance/btp_ongono.sqlite3" ]; then
	if command -v sqlite3 >/dev/null 2>&1; then
		sqlite3 "$APP_DIR/instance/btp_ongono.sqlite3" ".backup '$tmp/btp_ongono.sqlite3'"
	else
		cp -a "$APP_DIR/instance/btp_ongono.sqlite3" "$tmp/"
	fi
fi

if [ -d "$APP_DIR/instance/uploads" ]; then
	cp -a "$APP_DIR/instance/uploads" "$tmp/uploads"
fi
if [ -f "$APP_DIR/instance/secret_key" ]; then
	cp -a "$APP_DIR/instance/secret_key" "$tmp/secret_key"
fi
if [ -f "$APP_DIR/instance/notifications.log" ]; then
	cp -a "$APP_DIR/instance/notifications.log" "$tmp/"
fi

tar -C "$tmp" -czf "$DEST/btp-ongono-$stamp.tar.gz" .
find "$DEST" -name 'btp-ongono-*.tar.gz' -mtime +"$KEEP_DAYS" -delete

echo "Sauvegarde : $DEST/btp-ongono-$stamp.tar.gz"

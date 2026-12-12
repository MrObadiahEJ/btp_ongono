#!/usr/bin/env bash
# Démarrage local de Cameroun BTP Ongono.
# Usage : ./run.sh [options Flask, ex. --debug]
set -euo pipefail

cd "$(dirname "$0")"

# Charge .env s'il existe (les valeurs contenant des espaces doivent être citées).
if [ -f .env ]; then
  set -a
  # shellcheck disable=SC1091
  . ./.env
  set +a
fi

if [ ! -x .venv/bin/python ]; then
  echo "Création de l'environnement virtuel…"
  python3 -m venv .venv
fi

if ! .venv/bin/python -c "import flask" >/dev/null 2>&1; then
  echo "Installation des dépendances…"
  .venv/bin/pip install -r requirements.txt
fi

HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-5000}"

echo "Cameroun BTP Ongono — http://${HOST}:${PORT}"
echo "Administration        — http://${HOST}:${PORT}/admin/login"
echo

exec .venv/bin/flask --app app run --host "$HOST" --port "$PORT" "$@"

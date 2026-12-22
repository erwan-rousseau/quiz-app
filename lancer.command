#!/bin/bash
# Lance l'API (port 5000) et le site (port 3000). Ctrl+C arrête les deux.
cd "$(dirname "$0")" || exit 1

for port in 5000 3000; do
  if lsof -nP -iTCP:$port -sTCP:LISTEN >/dev/null 2>&1; then
    echo "Le port $port est déjà utilisé : arrête d'abord l'ancien serveur (ou le container Docker)."
    exit 1
  fi
done

# première fois : installation des dépendances
if [ ! -x quiz-api/venv/bin/flask ]; then
  python3 -m venv quiz-api/venv && quiz-api/venv/bin/pip install -r quiz-api/requirements.txt || exit 1
fi
if [ ! -x frontend/node_modules/.bin/vite ]; then
  npm --prefix frontend ci || exit 1
fi

stop() {
  trap - EXIT INT TERM HUP
  # en mode debug, Flask a un processus enfant : on arrête les deux
  pkill -P "$API" 2>/dev/null
  kill "$API" 2>/dev/null
  [ -n "$SITE" ] && kill "$SITE" 2>/dev/null
  exit
}
trap stop EXIT INT TERM HUP

quiz-api/venv/bin/flask --app quiz-api/app.py run --debug &
API=$!
(cd frontend && exec node_modules/.bin/vite --strictPort --open) &
SITE=$!
wait

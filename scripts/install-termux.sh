#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail

pkg update -y
pkg install -y python git
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env. Set NEXUS_API_TOKEN and NEXUS_OWNER_TOKEN before starting the API."
fi

mkdir -p data
printf '\nNEXUS SKY dependencies installed. Start with:\n  PYTHONPATH=backend uvicorn nexus_sky.main:app --host 127.0.0.1 --port 8765\n'

#!/bin/sh
# Makes and publishes one carousel
cd "$(dirname "$0")" || exit 1
set -a; . ./.env; set +a
echo "=== $(date)" >> run.log
pi --model "$MODEL" --no-session -p "${1:-Make and post one carousel from start to finish, following AGENTS.md.}" 2>&1 | tee -a run.log

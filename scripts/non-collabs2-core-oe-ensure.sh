#!/bin/sh
# Ensure CORE OE awareness on BIGBRO — knowledge substrate does not own compose
set -eu
echo "NON-COLLABS2-CORE-OE ensure BEGIN $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if ! command -v docker >/dev/null 2>&1; then
  echo "docker absent — run on BIGBRO for runtime stacks"
  exit 0
fi
for c in traefik-traefik-1 \
  authentik-lqhe-redis-1 authentik-lqhe-postgresql-1 \
  authentik-lqhe-authentik-worker-1 authentik-lqhe-authentik-server-1 \
  globexdata-appstack-db-1 globexdata-appstack-wp-1 \
  perplexica-xlet-tinyauth-1 perplexica-xlet-perplexica-1; do
  if docker ps -a --format '{{.Names}}' | grep -qx "$c"; then
    docker start "$c" >/dev/null 2>&1 || true
    st=$(docker inspect -f '{{.State.Running}}' "$c" 2>/dev/null || echo false)
    echo "C $c running=$st"
  else
    echo "ABSENT $c"
  fi
done
echo "SUBSTRATE=https://github.com/energycapitalx0/_non_collabs2"
echo "KNOWLEDGE_OSINT=OSINT/ (upstream untouched)"
echo "NON-COLLABS2-CORE-OE ensure END $(date -u +%Y-%m-%dT%H:%M:%SZ)"

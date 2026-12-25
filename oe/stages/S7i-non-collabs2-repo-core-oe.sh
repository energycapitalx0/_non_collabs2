#!/bin/sh
# S7i — CORE OE wire via _non_collabs2 substrate
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" "$ECXIOSX_PREFIX/substrates/non-collabs2" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S7i BEGIN non-collabs2-repo-core-oe" | tee -a "$LOG_DIR/boot.log"
REG="$(dirname "$0")/../core/CORE-OE-STACKS.json"
[ -f "$REG" ] && cp -a "$REG" "$ECXIOSX_PREFIX/core/CORE-OE-STACKS-NON-COLLABS2.json" 2>/dev/null || true
[ -f "$REG" ] && cp -a "$REG" "$ECXIOSX_PREFIX/substrates/non-collabs2/CORE-OE-STACKS.json" 2>/dev/null || true
echo "$TS STAGE S7i OK substrate=_non_collabs2" | tee -a "$LOG_DIR/boot.log"

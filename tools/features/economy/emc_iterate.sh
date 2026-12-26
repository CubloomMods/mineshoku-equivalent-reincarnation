#!/bin/bash
# Staged EMC generation: foundations -> components -> everything else. Each stage reruns ProjectE's mapper headless.
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../../.." && pwd)"
cd "$ROOT"; rm -f cache/entries_prev.json
base=data/emc_baseline.json
for L in -1 0 1 2; do
  python -m tools.features.economy.emc_gen $L $base | head -1
  bash tools/features/economy/emc_run.sh pass$L > cache/pass$L.out 2>&1
  echo "pass $L exploits: $(cat cache/pass$L.out)"
  base=cache/pass${L}_emc.json
done

#!/bin/bash
# Staged EMC generation: foundations -> components -> everything else. Each stage reruns ProjectE's mapper headless.
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
cd "$ROOT"; rm -f cache/entries_prev.json
base=tools/data/emc_baseline.json
for L in -1 0 1 2; do
  python -I tools/economy/emc_gen.py $L $base | head -1
  bash tools/economy/emc_run.sh pass$L > cache/pass$L.out 2>&1
  echo "pass $L exploits: $(cat cache/pass$L.out)"
  base=cache/pass${L}_emc.json
done

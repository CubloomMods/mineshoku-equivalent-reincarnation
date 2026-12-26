#!/bin/bash
# Re-run ProjectE mapping, drop pattern values that the exploit logger flags, until stable (max 5 rounds).
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../../.." && pwd)"
cd "$ROOT"
base=${1:-cache/conv4_emc.json}
for i in 1 2 3; do
  python -m tools.features.economy.emc_gen 2 $base | head -1
  bash tools/features/economy/emc_run.sh fin$i > cache/fin$i.out 2>&1
  echo "round $i exploits: $(cat cache/fin$i.out)"
  base=cache/fin${i}_emc.json
  python -m tools.features.economy.emc_autofix test/server/fin$i.log | tee cache/fin$i.fix
  grep -q "dropped 0 " cache/fin$i.fix && break
done

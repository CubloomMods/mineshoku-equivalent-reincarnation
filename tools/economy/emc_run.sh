#!/bin/bash
# emc_run.sh <logname> : copy overrides into test server, run reload, store pregenerated emc to cache/<logname>_emc.json
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
cd "$ROOT"
bash tools/testing/sync_overrides.sh
rm -f test/server/config/ProjectE/pregenerated_emc.json
bash tools/testing/run_server.sh $1 "$ROOT/tools/economy/cmds_reload.txt"
cp test/server/config/ProjectE/pregenerated_emc.json cache/$1_emc.json
grep -c "EMC Exploit" test/server/$1.log

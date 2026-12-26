#!/bin/bash
# emc_run.sh <logname> : copy overrides into test server, run reload, store pregenerated emc to cache/<logname>_emc.json
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../../.." && pwd)"
cd "$ROOT"
python -m packwright.features.testing.cli sync-overrides || exit 1
rm -f test/server/config/ProjectE/pregenerated_emc.json
python -m packwright.features.testing.cli run-server $1 tools/features/economy/cmds_reload.txt || exit 1
cp test/server/config/ProjectE/pregenerated_emc.json cache/$1_emc.json
grep -c "EMC Exploit" test/server/$1.log

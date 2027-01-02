#!/bin/bash
# usage: run_client.sh <logname> <timeout-seconds>
# Launches the isolated test client (portablemc, test/client) into TestWorld and kills it after the timeout.
# For a normal play session do NOT use this: start the client by hand so nothing is closed under you.
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
cd "$ROOT"
python -m packwright.features.testing.cli guard client || exit 1   # never start over a running client
cd "$ROOT/test/client"
mkdir -p mc/kubejs/server_scripts
cp "$ROOT/tools/testing/devtest/zz_test_autostop.js" mc/kubejs/server_scripts/
# The auto-stop script must not stay behind, or it would close a later play session.
trap 'rm -f "$ROOT/test/client/mc/kubejs/server_scripts/zz_test_autostop.js"' EXIT
( timeout "$2" python -m portablemc --main-dir main start neoforge::21.1.268 --mc-dir mc --username DevTester --join-world TestWorld --jvm-arg=-Xmx6G > "$1.log" 2>&1 )

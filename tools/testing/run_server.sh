#!/bin/bash
# usage: run_server.sh <logname> <cmdfile>
# Starts the isolated test server (test/server), feeds it console commands, then stops it. Log: test/server/<logname>.log
# cmdfile lines: "<seconds to wait> <console command>". The server needs about 40-60 s to boot, so wait at least 60 for the first command.
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
CMDS="$(readlink -f "$2")"          # resolve BEFORE changing directory, so a relative path works
cd "$ROOT/test/server"
feed(){ while read -r d c; do sleep $d; echo "$c"; done < "$CMDS"; sleep 5; echo stop; }
java @user_jvm_args.txt @libraries/net/neoforged/neoforge/21.1.268/win_args.txt nogui > "$1.log" 2>&1 < <(feed)

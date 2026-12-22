#!/bin/bash
ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
cd "$ROOT"
cp -r pack/overrides/. test/server/

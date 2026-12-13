#!/bin/bash
# Reproduce every computation behind this entry, from a clean checkout.
#   bash papers/verger-gaugry-2026-udt/verification/run_all.sh
# Python 3, standard library only; no network.  About 8 minutes.
set -u
cd "$(dirname "$0")/scripts"
mkdir -p ../logs
fail=0
for cmd in "waves.py" "selection.py" "twoblock.py" "smoothpairs.py 10000000" "audit_density.py" "audit_multiwave.py"; do
    name=$(echo "$cmd" | cut -d' ' -f1 | sed 's/\.py//')
    echo "=== $cmd"
    if python3 $cmd > "../logs/$name.log" 2>&1; then
        tail -1 "../logs/$name.log"
    else
        echo "FAILED (exit $?) -- see ../logs/$name.log"; fail=1
    fi
done
echo
echo "logs written to papers/verger-gaugry-2026-udt/verification/logs/"
exit $fail

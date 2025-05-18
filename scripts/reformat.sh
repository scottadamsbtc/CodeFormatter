#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "usage: scripts/reformat.sh <path>" >&2
  exit 2
fi

python3 cli.py --write "$@"


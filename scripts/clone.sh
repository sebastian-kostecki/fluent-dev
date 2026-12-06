#!/usr/bin/env bash
# Clone missing sub-repos listed in repos.txt, fast-forward the ones already cloned.
set -euo pipefail
cd "$(dirname "$0")/.."
while read -r dir url; do
  [[ -z "${dir:-}" || "$dir" == \#* ]] && continue
  if [[ -d "$dir/.git" ]]; then
    echo "==> $dir: pull"
    git -C "$dir" pull --ff-only
  else
    echo "==> $dir: clone $url"
    git clone "$url" "$dir"
  fi
done < repos.txt

#!/usr/bin/env bash
# Test every channel in the list.
set -euo pipefail
cd "$(dirname "$0")"
python3 kontrol.py liste.m3u

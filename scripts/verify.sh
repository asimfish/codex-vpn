#!/bin/sh
# Run from a checkout. Only build dependencies may require a package index.
set -eu
cd "$(dirname "$0")/.."
root=$(pwd)
python=${PYTHON:-python3}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"$python" -m unittest discover -s tests -v
"$python" -m unittest gateway_canary.test_gateway
"$python" -m venv "$work/venv"
bin="$work/venv/bin"
"$bin/python" -m pip wheel --no-deps --wheel-dir "$work" .
"$bin/python" -m pip install --no-index --no-deps "$work"/codex_vpn-*.whl
cd "$work"
unset PYTHONPATH
export HOME="$work/home"
mkdir "$HOME"
"$bin/codex-vpn" init
"$bin/python" "$root/tests/test_demo.py" -v
echo 'Installed dashboard and isolated CLI passed.'

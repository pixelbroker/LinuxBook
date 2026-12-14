#!/bin/sh
# Start the local JupyterLab site the PDF links open.
# Listens on this machine only, on port 8888, with no token, so a
# link of the form
#   http://127.0.0.1:8888/lab/tree/notebooks/<chapter>.ipynb
# opens while this process is running. Do not point it at a public
# address. Control-C stops it.
set -e
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
cd "$root"
if [ -x "$root/.venv/bin/jupyter" ]; then
  jupyter=$root/.venv/bin/jupyter
else
  jupyter=jupyter
fi
exec "$jupyter" lab \
  --no-browser \
  --ip=127.0.0.1 \
  --port=8888 \
  --port-retries=0 \
  --IdentityProvider.token= \
  --ServerApp.password=

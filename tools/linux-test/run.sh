#!/bin/sh
# Run a command in the Linux test container, with this repository
# mounted read-write at /book and HOME at /home/tester inside the
# container. Builds the image the first time.
#   tools/linux-test/run.sh bash -c 'echo $BASH_VERSION'
#   OFFICE=1 tools/linux-test/run.sh soffice --version
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
root=$(CDPATH= cd -- "$here/../.." && pwd)
image=linuxbook-test
if ! docker image inspect "$image" >/dev/null 2>&1; then
  docker build -t "$image" "$here"
fi
# OFFICE=1 adds LibreOffice, the SQLite ODBC driver, and pandas.
if [ "${OFFICE:-0}" = 1 ]; then
  if ! docker image inspect linuxbook-office >/dev/null 2>&1; then
    docker build -t linuxbook-office -f "$here/Dockerfile.office" "$here"
  fi
  image=linuxbook-office
fi
exec docker run --rm -i -v "$root":/book -w /book "$image" "$@"

#!/bin/sh
# Run a command in the Linux test container, with this repository
# mounted read-write at /book and HOME at /home/tester inside the
# container. Builds the image the first time.
#   tools/linux-test/run.sh bash -c 'echo $BASH_VERSION'
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
root=$(CDPATH= cd -- "$here/../.." && pwd)
image=linuxbook-test
if ! docker image inspect "$image" >/dev/null 2>&1; then
  docker build -t "$image" "$here"
fi
exec docker run --rm -i -v "$root":/book -w /book "$image" "$@"

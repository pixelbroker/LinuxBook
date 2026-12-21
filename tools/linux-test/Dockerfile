# A small Debian for testing the book's shell code on real Linux:
# bash 5, zsh, tcsh, util-linux script, GNU coreutils, sed, and awk.
# TeX is left out; the PDF builds on the host.
FROM debian:stable-slim
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      bash zsh tcsh bsdutils util-linux coreutils findutils grep sed \
      gawk git python3 python3-pytest make noweb procps less file ca-certificates \
 && rm -rf /var/lib/apt/lists/*
# A user whose home is inside the container, so a test never touches
# the host's home directory.
RUN useradd --create-home --shell /bin/bash tester
USER tester
WORKDIR /book

# A Young Person's Guide To Development In Linux

A literate programming workshop in the Unix tradition, by William P.
Newhall, Jr. Copyright (C) 2026 Digital Antiquities, LLC.

The noweb files in `noweb/` are the source.
From them the build produces a kaobook PDF, a Jupyter notebook for every
chapter, and a lab directory with a finished program and a started one.

The book assumes a Linux userland. Blue sidebars give a Debian
`apt` install line and a Fedora or RHEL `dnf` install line, plus
links to each program's home page, documentation, and a tour.

The printed book is six volumes: getting around and running things,
applications, programming, inside the machine, careers in computing,
and appendices.
Each chapter file is named for its chapter number, `noweb/chNN-slug.nw`,
and its notebook and lab use the same name: Chapter 14 is
`noweb/ch14-c-cpp.nw`, `notebooks/ch14-c-cpp.ipynb`, and
`labs/ch14-c-cpp/`. The overview is `ch00-overview.nw`, and Chapter 1
installs Linux. The appendices, `appendix-slug.nw`, cover boot
managers, accounts, packages, containers and Flatpak, configuration,
backups, and a glossary gathered from the chapters. An index at the back lists the headings and those terms. Each chapter opens
with something to run, then the mechanism, with cookbook sidebars, margin
photographs, and quizzes.

## Build

You need Python 3 and a TeX installation that can build a
[kaobook](https://github.com/fmarotta/kaobook). `make` uses `noweave`
(the `noweb` package) when it is installed, and `tools/nnw.py` when it
is not; the two write the same LaTeX, and `make check-weave` compares
them. `tools/nnw.py` is a copy of `nnw.py` from the
[nnw repository](https://github.com/pixelbroker/nnw).

```bash
make            # PDF, notebooks, and labs
make pdf        # the book only
make labs       # notebooks and project files
make slides     # short decks in presentations/
make clean
```

Notebooks expect Jupyter to be started from the repository root, so
paths such as `labs/...` resolve:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
tools/jupyter-lab.sh
```

`tools/jupyter-lab.sh` serves the notebooks at
`http://127.0.0.1:8888` on this machine, with no token, so the link
in each chapter's margin opens that chapter's notebook. Quizzes use
`ipywidgets`.
Shell, C, and SQL cells use the tools on your machine.

## Labs

`make labs` writes, for each chapter:

```
labs/<chapter>/README.md
labs/<chapter>/projects/complete/    # a finished version
labs/<chapter>/projects/started/     # the same program with a TODO
```

Edit the noweb source and tangle again. Editing a tangled file does not
last: the next `make` rebuilds it from the chunk.

## Photographs

Margin photographs are from Wikimedia Commons, public domain or
CC BY / CC BY-SA. Credits are in `images/photos/CREDITS.md`.
A missing file is omitted from the PDF rather than failing the build.

## Layout

```
noweb/          source
chapters/       woven LaTeX (generated)
notebooks/      Jupyter notebooks (generated)
labs/           project files (generated)
images/photos/  margin photographs and credits
tools/          tangle, weave post-process, notebook converter
```

The class files `kaobook.cls` and `kao*.sty` are the kaobook class
(LPPL). `noweb.sty` is the noweb LaTeX style.

## License

Code (programs, scripts, labs, and the code in the noweb sources) is
under the [MIT License](LICENSES/MIT.txt). The text (the book's prose,
the PDF, the slides, and the notebooks' prose) is copyright Digital
Antiquities, LLC, all rights reserved: you may read it here, but
copying, adapting, or publishing it needs written permission.
Third-party files keep their own licenses; see [LICENSE](LICENSE),
[NOTICE](NOTICE), and [images/photos/CREDITS.md](images/photos/CREDITS.md).

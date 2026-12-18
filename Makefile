PYTHON := PYTHONPATH=tools python3
NOWEB_SRC := $(sort $(wildcard noweb/*.nw))
CHAPTERS_TEX := $(patsubst noweb/%.nw,chapters/%.tex,$(NOWEB_SRC))
NOTEBOOKS := $(patsubst noweb/%.nw,notebooks/%.ipynb,$(NOWEB_SRC))

# noweave when it is installed, and otherwise tools/nnw.py, which
# writes the same bytes. make check-weave compares the two.
# tools/nnw.py is a copy of nnw.py from the nnw repository.
NNW_WEAVE := python3 tools/nnw.py weave -latex -delay
ifeq ($(origin NOWEAVE),undefined)
NOWEAVE := $(if $(shell command -v noweave),noweave -latex -delay,$(NNW_WEAVE))
endif

# A recipe that fails part-way leaves a half-written target behind, which
# make would then treat as up to date. Delete it instead.
.DELETE_ON_ERROR:

.PHONY: all weave tangle build-notebooks pdf slides labs clean check-weave

all: weave tangle build-notebooks pdf

weave: $(CHAPTERS_TEX)

tangle: $(NOWEB_SRC) tools/tangle.py
	$(PYTHON) tools/tangle.py

build-notebooks: $(NOTEBOOKS)

pdf: main.pdf

slides: $(NOWEB_SRC) tools/build_slides.py slides/preamble.tex
	$(PYTHON) tools/build_slides.py

labs: tangle build-notebooks

chapters/%.tex: noweb/%.nw tools/postprocess_tex.py | chapters
	$(NOWEAVE) $< > $@.raw
	$(PYTHON) tools/postprocess_tex.py $@.raw $@ $<
	rm -f $@.raw

notebooks/%.ipynb: noweb/%.nw tools/nw2nb.py tools/glossary.py
	mkdir -p notebooks
	$(PYTHON) tools/nw2nb.py $< $@

chapters/glossary-entries.tex: $(NOWEB_SRC) tools/gather_glossary.py | chapters
	$(PYTHON) tools/gather_glossary.py $@

main.pdf: main.tex $(CHAPTERS_TEX) chapters/glossary-entries.tex
	pdflatex -interaction=nonstopmode main.tex
	makeindex main
	pdflatex -interaction=nonstopmode main.tex
	makeindex main
	pdflatex -interaction=nonstopmode main.tex

check-weave:
	@command -v noweave >/dev/null 2>&1 || { echo "check-weave needs noweave"; exit 1; }
	@status=0; for nw in $(NOWEB_SRC); do \
	  noweave -latex -delay $$nw > /tmp/check-weave.noweb; \
	  $(NNW_WEAVE) $$nw > /tmp/check-weave.nnw; \
	  cmp -s /tmp/check-weave.noweb /tmp/check-weave.nnw \
	    || { echo "differs: $$nw"; status=1; }; \
	done; rm -f /tmp/check-weave.noweb /tmp/check-weave.nnw; \
	[ $$status = 0 ] && echo "nnw and noweave agree on $(words $(NOWEB_SRC)) files"; \
	exit $$status

chapters presentations:
	mkdir -p $@

clean:
	rm -rf chapters/*.tex notebooks/*.ipynb
	rm -f chapters/glossary-entries.tex
	rm -rf labs/*/projects labs/*/README.md code
	rm -f main.pdf main.aux main.log main.toc main.out main.mw
	rm -f main.idx main.ind main.ilg
	rm -f slides/*.aux slides/*.log slides/*.nav slides/*.snm slides/*.toc slides/*.out slides/*.pdf slides/ch*.tex slides/appendix-*.tex
	rm -f presentations/*.pdf

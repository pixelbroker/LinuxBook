PYTHON := PYTHONPATH=tools python3
NOWEB_SRC := $(sort $(wildcard noweb/*.nw))
CHAPTERS_TEX := $(patsubst noweb/%.nw,chapters/%.tex,$(NOWEB_SRC))
NOTEBOOKS := $(patsubst noweb/%.nw,notebooks/%.ipynb,$(NOWEB_SRC))

.PHONY: all weave tangle build-notebooks pdf slides labs clean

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
	noweave -latex -delay $< > $@.raw
	$(PYTHON) tools/postprocess_tex.py $@.raw $@ $<
	rm -f $@.raw

notebooks/%.ipynb: noweb/%.nw tools/nw2nb.py tools/glossary.py
	mkdir -p notebooks
	$(PYTHON) tools/nw2nb.py $< $@

main.pdf: main.tex $(CHAPTERS_TEX)
	pdflatex -interaction=nonstopmode main.tex
	pdflatex -interaction=nonstopmode main.tex

chapters presentations:
	mkdir -p $@

clean:
	rm -rf chapters/*.tex notebooks/*.ipynb
	rm -rf labs/*/projects labs/*/README.md code
	rm -f main.pdf main.aux main.log main.toc main.out main.mw
	rm -f slides/*.aux slides/*.log slides/*.nav slides/*.snm slides/*.toc slides/*.out slides/*.pdf slides/ch*.tex
	rm -f presentations/*.pdf

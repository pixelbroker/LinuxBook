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

chapters/glossary-entries.tex: $(NOWEB_SRC) tools/gather_glossary.py | chapters
	$(PYTHON) tools/gather_glossary.py $@

main.pdf: main.tex $(CHAPTERS_TEX) chapters/glossary-entries.tex
	pdflatex -interaction=nonstopmode main.tex
	makeindex main
	pdflatex -interaction=nonstopmode main.tex
	makeindex main
	pdflatex -interaction=nonstopmode main.tex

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

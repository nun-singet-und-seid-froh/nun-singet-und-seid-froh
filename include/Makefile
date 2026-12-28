SHELL=/bin/bash

DIRNAME=$(shell basename "$(PWD)")
META=meta.ily
LYS=score.ly voices.ily $(META) lyrics.ily output.ily ../../../include/header.ily ../../../include/paper.ily ../../../include/sound.ily ../../../include/version.ily
NSUSF := $(shell git rev-parse --show-toplevel)
LILYHOST := $(shell command -v lilypond)
VOLUMESUFFIX := $(if $(and $(shell command -v getenforce),$(findstring Enforcing,$(shell getenforce))),:Z,)
LILYDOCKER := docker run -e LANG=C.UTF-8 -e LC_ALL=C.UTF-8 -v "$(NSUSF):$(NSUSF)$(VOLUMESUFFIX)" -w "$(PWD)" --rm ghcr.io/nun-singet-und-seid-froh/lilypond:v0.10.0 lilypond
LILY := $(or $(LILYHOST),$(LILYDOCKER))
PAC_STAMP := .point-and-click
PAC_DEP := $(wildcard $(PAC_STAMP))

all: standalone midi zip

standalone: $(DIRNAME).pdf

edit: $(PAC_STAMP)

midi: $(DIRNAME).midi

zip: $(DIRNAME).zip

$(DIRNAME).zip: $(DIRNAME).pdf $(DIRNAME).midi
	zip "$(DIRNAME)" *.pdf *.midi

$(DIRNAME)_(midis).zip: $(DIRNAME).pdf $(DIRNAME).midi
	zip "$(DIRNAME)" *.midi

$(DIRNAME).pdf $(DIRNAME).midi: $(LYS) $(PAC_DEP)
	$(LILY) -dno-point-and-click -o "$(DIRNAME)" $<
	rm -f "$(PAC_STAMP)"

$(PAC_STAMP): $(LYS)
	$(LILY) -o "$(DIRNAME)" $<
	touch "$(PAC_STAMP)"

clean:
	rm -f *.pdf
	rm -f *.midi
	rm -f *.zip
	rm -f mediawiki.txt
	rm -f "$(PAC_STAMP)"

.PHONY: all clean midi standalone zip edit

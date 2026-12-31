SHELL=/bin/bash

DIRNAME=$(shell basename "$(PWD)")
META=meta.ily
LYS=score.ly voices.ily $(META) lyrics.ily output.ily ../../../include/header.ily ../../../include/paper.ily ../../../include/sound.ily
IMAGE := ghcr.io/nun-singet-und-seid-froh/utils:v0.17.0
NSUSF := $(shell git rev-parse --show-toplevel)
VOLUMESUFFIX := $(if $(and $(shell command -v getenforce),$(findstring Enforcing,$(shell getenforce))),:Z,)
DOCKERRUN := docker run -e LANG=C.UTF-8 -e LC_ALL=C.UTF-8 -v "$(NSUSF):$(NSUSF)$(VOLUMESUFFIX)" -w "$(PWD)" --rm

ifeq ($(NSUSF_IN_CONTAINER),1)
LILY := lilypond
ZIP := zip
else
LILY := $(DOCKERRUN) $(IMAGE) lilypond
ZIP := $(DOCKERRUN) $(IMAGE) zip
endif

PAC_STAMP := .point-and-click
PAC_DEP := $(wildcard $(PAC_STAMP))

all: standalone midi zip

standalone: $(DIRNAME).pdf

edit: $(PAC_STAMP)

midi: $(DIRNAME).midi

zip: $(DIRNAME).zip

$(DIRNAME).zip: $(DIRNAME).pdf $(DIRNAME).midi
	$(ZIP) "$(DIRNAME)" *.pdf *.midi

$(DIRNAME)_(midis).zip: $(DIRNAME).pdf $(DIRNAME).midi
	$(ZIP) "$(DIRNAME)" *.midi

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

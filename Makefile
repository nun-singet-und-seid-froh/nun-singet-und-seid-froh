NSUSF := $(shell git rev-parse --show-toplevel)
IMAGE := ghcr.io/nun-singet-und-seid-froh/utils:v0.16.0
VOLUMESUFFIX := $(if $(and $(shell command -v getenforce),$(findstring Enforcing,$(shell getenforce))),:Z,)
GITCOMMON := $(shell cd "$$(git rev-parse --git-common-dir)" && pwd)
GITMOUNT := $(if $(filter $(NSUSF)%,$(GITCOMMON)),,-v "$(GITCOMMON):$(GITCOMMON)$(VOLUMESUFFIX)")

ifeq ($(NSUSF_IN_CONTAINER),1)
SITE := python3 tools/build_site.py --output site
else
SITE := docker run -e LANG=C.UTF-8 -e LC_ALL=C.UTF-8 -e NSUSF_IN_CONTAINER=1 -v "$(NSUSF):$(NSUSF)$(VOLUMESUFFIX)" $(GITMOUNT) -w "$(NSUSF)" --rm $(IMAGE) python3 tools/build_site.py --output site
endif

site:
	$(SITE)

local:
	python3 tools/build_site.py --local --output build

clean-site:
	rm -rf site

.PHONY: site local clean-site

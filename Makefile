site:
	python3 tools/build_site.py --output site

local:
	python3 tools/build_site.py --local --output build

clean-site:
	rm -rf site

.PHONY: site local clean-site

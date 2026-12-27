site:
	python3 tools/build_site.py --output site

clean-site:
	rm -rf site

.PHONY: site clean-site

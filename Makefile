# Game Design Research Makefile

.PHONY: all install format format-check analyze test test-ci fix upgrade validate audit build site clean

all: format-check analyze test

install:
	@true

format:
	@true

format-check:
	@python3 -c "import pathlib, sys; exts={'.md','.json','.py','.yml','.yaml'}; skip={'.git','__pycache__','_site'}; bad=[str(p) for p in sorted(pathlib.Path('.').rglob('*')) if p.is_file() and not skip.intersection(p.parts) and p.suffix in exts and b'\r\n' in p.read_bytes()]; sys.exit('CRLF line endings in: ' + ', '.join(bad) if bad else 0)"

analyze: validate audit

test: site

test-ci: format-check analyze test

fix: format

upgrade:
	@echo "Workflow action SHAs in .github/workflows are updated weekly by Dependabot."

validate:
	python3 scripts/validate_repo.py

audit:
	python3 scripts/audit_topic.py --all

build:
	python3 scripts/build_topic.py --all

site:
	python3 scripts/build_site.py --out _site --verify

clean:
	rm -rf _site

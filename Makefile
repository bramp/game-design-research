.PHONY: validate audit build site

validate:
	python3 scripts/validate_repo.py

audit:
	python3 scripts/audit_topic.py --all

build:
	python3 scripts/build_topic.py --all

site:
	python3 scripts/build_site.py --out _site --verify

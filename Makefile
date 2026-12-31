# Game Design Research Makefile

PYTHON    ?= python3
BOOKS_DIR ?= _books
SITE_DIR  ?= _site

# Discover "<slug>:<output_stem>" pairs dynamically from topics/*/topic.json
TOPIC_SPECS := $(shell $(PYTHON) -c "import json, pathlib; print(' '.join(f'{td.name}:{(m.get(\"output_stem\") or (pathlib.Path(m[\"compiled_filename\"]).stem if m.get(\"compiled_filename\") else td.name.replace(\"-\", \"_\")))}' for td in sorted(pathlib.Path('topics').iterdir()) if (td / 'topic.json').exists() and (m := json.loads((td / 'topic.json').read_text())) is not None))")

FONTS          := $(wildcard assets/fonts/*.ttf assets/fonts/*.otf)
NODE_STAMP     := scripts/book_renderer/node_modules/.installed
BOOK_CODE_DEPS := scripts/build_books.py $(wildcard scripts/book_lib/*.py) scripts/book_renderer/render_assets.mjs $(FONTS) $(NODE_STAMP)
SITE_DEPS      := scripts/build_site.py scripts/tracks_loader.py $(wildcard scripts/site_lib/*.py) $(wildcard scripts/site_templates/* scripts/site_templates/icons/*.svg) README.md $(wildcard topics/*/README.md topics/*/topic.json topics/*/chapters/*.md topics/*/screenshots/* topics/*/screenshots/tracks/*.svg topics/*/screenshots/ref_crops/*.png topics/*/screenshots_manifest.json topics/*/tracks/*.json topics/*/cover.jpg)

COVER_TARGETS :=
BOOK_METAS    :=

define TOPIC_RULES
$(eval _SLUG := $(1))
$(eval _STEM := $(2))

.PHONY: cover-$(_SLUG)
cover-$(_SLUG):
	$(PYTHON) scripts/build_books.py --topic $(_SLUG) --covers-only --out $(BOOKS_DIR)

$(BOOKS_DIR)/$(_SLUG)/meta.json: topics/$(_SLUG)/topic.json topics/$(_SLUG)/README.md $(wildcard topics/$(_SLUG)/cover.jpg topics/$(_SLUG)/cover_art.jpg) $(wildcard topics/$(_SLUG)/chapters/*.md) $(wildcard topics/$(_SLUG)/screenshots/*) $(wildcard topics/$(_SLUG)/screenshots/tracks/*.svg) $(wildcard topics/$(_SLUG)/screenshots_manifest.json) $(BOOK_CODE_DEPS)
	$(PYTHON) -u scripts/build_books.py --topic $(_SLUG) --out $(BOOKS_DIR) --skip-cover --no-manifest --verify

$(BOOKS_DIR)/$(_SLUG)/$(_STEM).pdf $(BOOKS_DIR)/$(_SLUG)/$(_STEM).epub: $(BOOKS_DIR)/$(_SLUG)/meta.json
	@test -f $$@ || (rm -f $$< && $(MAKE) $$<)

.PHONY: book-$(_SLUG)
book-$(_SLUG): $(BOOKS_DIR)/$(_SLUG)/$(_STEM).pdf $(BOOKS_DIR)/$(_SLUG)/$(_STEM).epub

COVER_TARGETS += cover-$(_SLUG)
BOOK_METAS    += $(BOOKS_DIR)/$(_SLUG)/meta.json
endef

$(foreach spec,$(TOPIC_SPECS),$(eval $(call TOPIC_RULES,$(word 1,$(subst :, ,$(spec))),$(word 2,$(subst :, ,$(spec))))))

$(NODE_STAMP): scripts/book_renderer/package.json scripts/book_renderer/package-lock.json
	npm --prefix scripts/book_renderer ci
	@touch $@

$(BOOKS_DIR)/manifest.json: $(BOOK_METAS)
	$(PYTHON) scripts/build_books.py --out $(BOOKS_DIR) --merge-manifest

$(SITE_DIR)/index.html: $(SITE_DEPS)
	$(PYTHON) scripts/build_site.py --out $(SITE_DIR) --verify

$(SITE_DIR)/books-manifest.json: $(BOOKS_DIR)/manifest.json $(SITE_DEPS)
	$(PYTHON) scripts/build_site.py --out $(SITE_DIR) --books-dir $(BOOKS_DIR) --verify

.PHONY: all install format format-check analyze test test-ci fix upgrade validate verify-tracks edit-tracks render-tracks render-track-proofs tracks audit covers books site site-full clean clean-books clean-site

all: format-check analyze test

install:
	$(PYTHON) -m pip install -r scripts/requirements-site.txt

format:
	@true

format-check:
	$(PYTHON) scripts/validate_repo.py --format-check

analyze: validate audit

test: site

test-ci: format-check analyze test

fix: format

upgrade:
	@echo "Workflow action SHAs in .github/workflows are updated weekly by Dependabot."

validate:
	$(PYTHON) scripts/validate_repo.py
	$(PYTHON) scripts/verify_track_overlays.py --check

verify-tracks:
	$(PYTHON) scripts/verify_track_overlays.py --check

edit-tracks:
	$(PYTHON) scripts/serve_track_editor.py

render-tracks:
	$(PYTHON) scripts/verify_track_overlays.py --check
	$(PYTHON) scripts/render_f1_tracks.py

render-track-proofs:
	$(PYTHON) scripts/verify_track_overlays.py --check --render

tracks: render-tracks render-track-proofs

audit:
	$(PYTHON) scripts/audit_topic.py --all

covers: $(COVER_TARGETS)

books: $(BOOKS_DIR)/manifest.json

site: $(SITE_DIR)/index.html

site-full: $(SITE_DIR)/books-manifest.json

clean-books:
	rm -rf $(BOOKS_DIR)

clean-site:
	rm -rf $(SITE_DIR)

clean: clean-books clean-site

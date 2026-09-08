# Settlement Radio — every operation has a target (ARCHITECTURE §17).
# Targets appear here only when they run; ADMIN.md documents them only after that.

SHELL := /bin/bash
.DEFAULT_GOAL := help
.PHONY: help setup check doctor music-albums music-screen music-dispatch music-analyse music-tag music-catalogue
.PHONY: imaging-analyse imaging-tag canon-lint

help:  ## list the targets that exist today
	@echo "Settlement Radio — make targets"
	@echo
	@grep -E '^[a-z-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-14s\033[0m %s\n", $$1, $$2}'
	@echo
	@echo "  ARCHITECTURE §17 lists the rest. They arrive with the task that builds them."

setup:  ## install deps and hooks, check system tools
	@command -v brew >/dev/null || { echo "Homebrew is required: https://brew.sh"; exit 1; }
	@command -v uv   >/dev/null || brew install uv
	@command -v gitleaks >/dev/null || brew install gitleaks
	uv sync --frozen
	uv run pre-commit install --install-hooks
	@echo
	@if [ ! -f .env ]; then \
		echo "next: cp .env.example .env && chmod 600 .env, then fill in every line"; \
		echo "      then: make doctor"; \
	else \
		$(MAKE) --no-print-directory doctor; \
	fi

check:  ## ruff + mypy + module sizes + unit tests + music wiki + canon sources (fast, model-free; the pre-push gate)
	uv run ruff format --check .
	uv run ruff check .
	uv run mypy
	@over=$$(find src tests -name '*.py' ! -name 'store.py' -exec wc -l {} + \
		| awk '$$2 != "total" && $$1 > 400 {print "  " $$2 ": " $$1 " lines"}'); \
	if [ -n "$$over" ]; then echo "§31: modules over 400 lines:"; echo "$$over"; exit 1; fi
	uv run pytest tests/unit
	uv run station canon-lint

canon-lint:  ## check canon source identities, structure and explicit links (JSON=1 for parsed sources)
	@uv run station canon-lint $(if $(filter 1,$(JSON)),--json,)

doctor:  ## check config and system tools on this machine
	@uv run station doctor

music-albums:  ## list every album in the wiki, with its id and layer (GENRE= optional)
	@uv run station music-albums $(if $(GENRE),--genre $(GENRE),)

music-screen:  ## screen a genre's invented names against Wikidata (GENRE= optional)
	@uv run station music-screen $(if $(GENRE),--genre $(GENRE),)

music-dispatch:  ## file a pile of Suno takes into music/audio/, proved against their lyrics (GENRE= optional)
	@uv run station music-dispatch $(if $(GENRE),--genre $(GENRE),) $(if $(RAW),--raw $(RAW),)

music-analyse:  ## measure every take: duration, intro ramp, outro type (ALBUM= optional)
	@uv run station music-analyse $(if $(ALBUM),--album $(ALBUM),)

music-tag:  ## write licence, date, model and AI marker into every take (ALBUM= optional)
	@uv run station music-tag $(if $(ALBUM),--album $(ALBUM),)

music-catalogue:  ## build music/catalogue.yaml — the one file the station's database ingests
	@uv run station music-catalogue

imaging-analyse:  ## measure every piece of imaging: length, run-up, energy, loop seam (PIECE= optional)
	@uv run station imaging-analyse $(if $(PIECE),--piece $(PIECE),)

imaging-tag:  ## write licence, date, model and AI marker into every piece of imaging (PIECE= optional)
	@uv run station imaging-tag $(if $(PIECE),--piece $(PIECE),)

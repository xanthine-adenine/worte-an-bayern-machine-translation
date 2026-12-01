.DEFAULT_GOAL := help

hash := \#
.PHONY: $(shell awk -F: '/^[a-zA-Z0-9_-]+:.*$(hash)$(hash) / { print $$1 }' $(MAKEFILE_LIST))

help: ## Show this usage guide.
	@printf 'Usage: make <target>\n\n'
	@awk -F ':.*## ' '/^[a-zA-Z0-9_-]+:.*## / { printf "  %-12s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

check: ## Check scripts/ with Ruff.
	uv run ruff check scripts/

check-fix: ## Check scripts/ with Ruff and fix issues if possible.
	uv run ruff check scripts/

format: ## Format scripts/ with Ruff.
	uv run ruff format scripts/

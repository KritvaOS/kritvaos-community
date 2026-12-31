#==============================================================================
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
#
# File        : Makefile
# Description : KritvaOS Community repository development commands
#
# Component   : Infrastructure
# Module      : Development Infrastructure
# Layer       : Development Infrastructure
#
# Requirements: REPO-001
# API         : GNU Make
#
# Author      : KritvaOS
# Created     : 26-09-2026
#==============================================================================

#------------------------------------------------------------------------------
# Project Configuration
#------------------------------------------------------------------------------

# Kritva Makefile standard (kritva-program v2/planning/standards/MAKEFILE_STANDARD.md): `make` or `make help` lists the targets.
# A target is documented by `name: ## text` on its rule line; `##@ Name` starts a help group.
# An unimplemented gate exits 3 (NOT_IMPLEMENTED). It is never a pass.
.DEFAULT_GOAL := help
.PHONY: help

##@ Help
help: ## Show this list
	@awk 'BEGIN { FS = ":.*##"; printf "\nUsage: make <target> [VAR=value ...]\n" } \
	  /^##@/ { g = substr($$0, 5); next } \
	  /^[a-zA-Z0-9_.-]+:[^=].*##/ { if (g != "") { printf "\n%s\n", g; g = "" }; sub(/^ +/, "", $$2); printf "  %-24s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

PROJECT_NAME := kritvaos-community

SCRIPT_DIR := scripts
CONFIG_DIR := config

PYTHON := python3

HEADER_CHECKER := $(SCRIPT_DIR)/lint/check_source_headers.py

#------------------------------------------------------------------------------
# Default Target
#------------------------------------------------------------------------------

#------------------------------------------------------------------------------
# Help
#
# Targets containing "##" are automatically displayed by "make help".
#------------------------------------------------------------------------------

#------------------------------------------------------------------------------
# Repository Information
#------------------------------------------------------------------------------
##@ Repository Information

.PHONY: info

info: ## Show repository information
	@echo ""
	@echo "KritvaOS Community"
	@echo "=================="
	@echo "Project        : $(PROJECT_NAME)"
	@echo "Python         : $(PYTHON)"
	@echo "Header Checker : $(HEADER_CHECKER)"
	@echo ""

#------------------------------------------------------------------------------
# Source Header Check
#
# Validate all tracked source/config files using the centralized KritvaOS
# source-header policy.
#------------------------------------------------------------------------------
##@ Source Header Check

.PHONY: header-check

header-check: ## Validate KritvaOS source headers
	@echo "[header-check] Validating source headers..."
	$(PYTHON) $(HEADER_CHECKER) --mode tracked --strict

#------------------------------------------------------------------------------
# README standard check
#
# Structural check of README.md only (metadata, topics, relative links,
# placeholders). A PASS does not show that the content is accurate.
#------------------------------------------------------------------------------
##@ README standard check

.PHONY: check-readme

check-readme: ## Structural check of README.md against the Kritva README standard, then the README facts check
	$(PYTHON) $(SCRIPT_DIR)/check_readme.py README.md
	$(PYTHON) $(SCRIPT_DIR)/check_readme_facts.py README.md

#------------------------------------------------------------------------------
# Test Source Header Checker
#
# NOTE:
# The regression tests for the Source Header Checker are maintained in the
# canonical kritvaos-source-header-check repository.
#
# This repository intentionally does not maintain the checker regression suite.
#------------------------------------------------------------------------------
##@ Test Source Header Checker

.PHONY: header-check-version

header-check-version: ## Show installed source-header checker version
	@echo "[header-check] Version:"
	@cat $(CONFIG_DIR)/source_header_check.version

#------------------------------------------------------------------------------
# Git Status
#------------------------------------------------------------------------------
##@ Git Status

.PHONY: status

status: ## Show Git repository status
	@git status --short --branch

#------------------------------------------------------------------------------
# Git Branch
#------------------------------------------------------------------------------
##@ Git Branch

.PHONY: branch

branch: ## Show current Git branch
	@git branch --show-current

#------------------------------------------------------------------------------
# Submodules
#
# Initialize and update all KritvaOS repository submodules.
#------------------------------------------------------------------------------
##@ Submodules

.PHONY: submodules

submodules: ## Initialize and update Git submodules
	@echo "[submodules] Updating submodules..."
	git submodule update --init --recursive

#------------------------------------------------------------------------------
# Submodule Status
#------------------------------------------------------------------------------
##@ Submodule Status

.PHONY: submodule-status

submodule-status: ## Show Git submodule status
	@git submodule status --recursive

#------------------------------------------------------------------------------
# Repository Validation
#
# Main local validation target before creating a pull request.
#
# Keep this target lightweight. Component repositories such as kritva-core
# perform their own build and unit-test validation.
#------------------------------------------------------------------------------
##@ Repository Validation

.PHONY: check

check: header-check ## Run all community repository checks
	@echo ""
	@echo "[check] All community repository checks passed."

#------------------------------------------------------------------------------
# Git Configuration
#------------------------------------------------------------------------------
##@ Git Configuration

.PHONY: git-hooks

git-hooks: ## Show configured Git hooks path
	@echo "[git] core.hooksPath:"
	@git config --get core.hooksPath || echo "(not configured)"

#------------------------------------------------------------------------------
# Clean
#
# Community repository normally has no build artifacts. This target removes
# common local/generated directories only when they exist.
#------------------------------------------------------------------------------
##@ Clean

.PHONY: clean

clean: ## Remove local generated artifacts
	@echo "[clean] Removing local generated artifacts..."
	rm -rf build/
	rm -rf out/
	@echo "[clean] Done."

#------------------------------------------------------------------------------
# Development Environment
#------------------------------------------------------------------------------
##@ Development Environment

.PHONY: environment

environment: ## Show development environment information
	@echo ""
	@echo "Development Environment"
	@echo "======================="
	@echo "OS:"
	@uname -srm
	@echo ""
	@echo "Python:"
	@$(PYTHON) --version
	@echo ""
	@echo "Git:"
	@git --version
	@echo ""
	@echo "Make:"
	@make --version | head -n 1
	@echo ""

#------------------------------------------------------------------------------
# Repository Structure
#------------------------------------------------------------------------------
##@ Repository Structure

.PHONY: tree

tree: ## Show repository structure
	@if command -v tree >/dev/null 2>&1; then \
		tree -L 3 -I '.git|build|out'; \
	else \
		echo "[tree] 'tree' command is not installed."; \
		echo "[tree] Install it with: sudo apt install tree"; \
	fi

#------------------------------------------------------------------------------
# Documentation
#------------------------------------------------------------------------------
##@ Documentation

.PHONY: docs

docs: ## Show documentation locations
	@echo ""
	@echo "KritvaOS Community Documentation"
	@echo "================================"
	@echo "Architecture : docs/architecture/"
	@echo "Development  : docs/development/"
	@echo "Requirements  : docs/requirements/"
	@echo "Design        : docs/design/"
	@echo "User          : docs/user/"
	@echo ""

#------------------------------------------------------------------------------
# Pull Request Preparation
#
# Recommended command before opening a pull request.
#------------------------------------------------------------------------------
##@ Pull Request Preparation

.PHONY: pre-pr

pre-pr: check status ## Run checks and show repository status
	@echo ""
	@echo "[pre-pr] Repository is ready for review."

#------------------------------------------------------------------------------
# End
#------------------------------------------------------------------------------
##@ End

##@ Preflight
# "make preflight" is the one command to run before pushing. It runs the checks CI runs on a pull request
# that can run on this machine, keeps going after a failure, prints a summary, fixes nothing and never
# fetches or installs anything. Not mirrored: secret-scan (gitleaks), the toolchain validation (it runs in the development container) and the matrix variants.
# PREFLIGHT_BASE is the branch the commits are compared with; run "git fetch origin" first.
# PREFLIGHT_SKIP_BUILD=1 leaves out the build and test step (the pre-push hook does this for pushes that change no code).
.PHONY: preflight preflight-commits ci-policy-test ci-policy-check conflict-markers action-pins readme-test commit-tests progress-check integration-manifest-check integration-manifest-test status-tests status-facts-check status-schema-check build-test hooks-install preflight-hook-on preflight-hook-off

PREFLIGHT_BASE ?= origin/main
PREFLIGHT_STEPS := ci-policy-test ci-policy-check check check-readme readme-test commit-tests preflight-commits conflict-markers action-pins progress-check status-tests status-facts-check status-schema-check integration-manifest-test integration-manifest-check build-test

preflight: ## Run the CI checks locally and report every failure (PREFLIGHT_BASE=origin/main)
	@fail=""; \
	for step in $(if $(PREFLIGHT_SKIP_BUILD),$(filter-out build-test,$(PREFLIGHT_STEPS)),$(PREFLIGHT_STEPS)); do \
	  echo ""; echo "[preflight] >>> $$step"; \
	  if $(MAKE) --no-print-directory $$step; then :; else fail="$$fail $$step"; fi; \
	done; \
	echo ""; \
	$(if $(PREFLIGHT_SKIP_BUILD),echo "[preflight] Build and test step skipped (PREFLIGHT_SKIP_BUILD is set); CI still runs it.";) \
	if [ -n "$$fail" ]; then \
	  echo "[preflight] FAILED:$$fail"; \
	  echo "[preflight] Fix these, then run make preflight again. CI would reject this push."; \
	  exit 1; \
	fi; \
	echo "[preflight] All preflight checks passed. CI also runs secret-scan."

preflight-commits: ## Check the commits since PREFLIGHT_BASE: message rules and commit format (DCO sign-off check paused)
	@git rev-parse --verify --quiet "$(PREFLIGHT_BASE)^{commit}" >/dev/null || { echo "[preflight-commits] $(PREFLIGHT_BASE) not found. Run: git fetch origin"; exit 2; }
	@$(PYTHON) scripts/security/check_commit_messages.py --range "$(PREFLIGHT_BASE)..HEAD"
	@$(PYTHON) scripts/security/check_commit_format.py --range "$(PREFLIGHT_BASE)..HEAD"

conflict-markers: ## Check the files changed since PREFLIGHT_BASE for merge-conflict markers (same as the commit-message-check workflow)
	@git rev-parse --verify --quiet "$(PREFLIGHT_BASE)^{commit}" >/dev/null || { echo "[conflict-markers] $(PREFLIGHT_BASE) not found. Run: git fetch origin"; exit 2; }
	@git diff --name-only --diff-filter=AMR -z "$(PREFLIGHT_BASE)...HEAD" | xargs -0 -r $(PYTHON) scripts/security/check_conflict_markers.py

action-pins: ## Test the action-pin checker, then check that every GitHub Actions uses: is pinned to a commit SHA (same as the commit-message-check workflow)
	@$(PYTHON) scripts/security/test_check_action_pins.py
	@$(PYTHON) scripts/security/check_action_pins.py .github

commit-tests: ## Run the commit checker and conflict-marker checker unit tests (same as the commit-message-check workflow)
	@$(PYTHON) -m unittest discover -s tests/commit_message_check
	@$(PYTHON) scripts/security/test_check_conflict_markers.py

ci-policy-test: ## Run the CI policy checker unit tests (needs PyYAML: scripts/ci/requirements-ci.txt)
	@$(PYTHON) -m unittest discover -s tests/ci_policy

ci-policy-check: ## Check that only light workflows start by themselves (kritva-standard ci/CI_POLICY.md)
	@$(PYTHON) scripts/ci/check_ci_policy.py

readme-test: ## Run the README checker unit tests
	@$(PYTHON) -m unittest discover -s tests/readme_check

progress-check: ## Check the progress report against its snapshot
	@$(PYTHON) scripts/progress_report.py --check

integration-manifest-check: ## Enforced check of the gitlinks and harness pins against integration/manifest.json (D-235); fails on a discrepancy, registration-only gitlinks are exempt
	@$(PYTHON) scripts/check_integration_manifest.py --enforce

integration-manifest-test: ## Run the integration manifest checker tests (same as the light check in CI)
	@$(PYTHON) -m unittest discover -s tests/python/integration_manifest -p 'test_*.py'

status-tests: ## Run the status generator tests
	@$(PYTHON) -m unittest scripts/test_gen_status.py

status-facts-check: ## Check status facts against the planning records
	@$(PYTHON) scripts/gen_status.py --check-facts

status-schema-check: ## Check the vendored schema hash and validate status/status.json (needs jsonschema 4.26.0, as CI installs)
	@cd status && sha256sum -c status.schema.json.sha256
	@$(PYTHON) -c 'import jsonschema' 2>/dev/null || { echo "[status-schema-check] jsonschema is not installed (CI uses 4.26.0). In a virtualenv: python3 -m pip install --require-hashes --no-deps -r scripts/ci/requirements-status.txt"; exit 1; }
	@$(PYTHON) -c "import json, jsonschema; s = json.load(open('status/status.schema.json')); r = json.load(open('status/status.json')); jsonschema.Draft202012Validator(s).validate(r); assert r['schema_version'] == '2.0', 'unsupported schema_version'; print('status.json valid; tasks:', len(r['tasks']))"

build-test: ## Configure (Debug preset), build and run the CTest suite (needs cmake and the core submodule: make submodules)
	@test -f core/CMakeLists.txt || { echo "[build-test] The core submodule is not checked out. Run: make submodules"; exit 1; }
	cmake --preset debug
	cmake --build build/debug
	ctest --test-dir build/debug --output-on-failure

hooks-install: ## Enable the repository Git hooks (.githooks): make preflight runs before every git push
	git config core.hooksPath .githooks
	@echo "[hooks] core.hooksPath set to .githooks; pre-push runs make preflight."
	@echo "[hooks] Turn it off with: make preflight-hook-off. Skip it once with: git push --no-verify"

preflight-hook-on: ## Run "make preflight" before every git push (the default after hooks-install)
	git config kritva.preflightOnPush true
	@echo "[hooks] pre-push preflight is ON for this clone. It needs core.hooksPath (make hooks-install)."

preflight-hook-off: ## Turn off the pre-push preflight in this clone (CI still runs every check)
	git config kritva.preflightOnPush false
	@echo "[hooks] pre-push preflight is OFF for this clone."

##@ Format check
.PHONY: format-check
format-check: ## clang-format ratchet over the tracked C/C++ files: no file may exceed config/clang_format_baseline.json (needs clang-format 18)
	@$(PYTHON) -m unittest discover -s tests/format_check
	@$(PYTHON) $(SCRIPT_DIR)/lint/check_format.py

PREFLIGHT_STEPS += format-check

##@ Gates (unimplemented gates exit 3)
define not_implemented
	@echo "NOT_IMPLEMENTED: $(1) has no tests yet; this is not a pass"; exit 3
endef

# CTest selections. Every test that tests/CMakeLists.txt defines matches exactly one of the two patterns
# (tests/make_targets checks this). Core's own tests (kritva_core_*) run only in `make test` and build-test.
UNIT_TESTS := _(unit|hygiene|consistency)$$
INTEGRATION_TESTS := _(integration|system|sanity)$$
CTEST_DEBUG := ctest --test-dir build/debug --output-on-failure --no-tests=error -E '^kritva_core_'
TEST_STEPS := build-test readme-test commit-tests status-tests make-targets-test integration-manifest-test test-sense-motion

.PHONY: build print-%
build: ## Configure with the Debug preset and build (needs cmake and the core submodule: make submodules)
	@test -f core/CMakeLists.txt || { echo "[build] The core submodule is not checked out. Run: make submodules"; exit 1; }
	cmake --preset debug
	cmake --build build/debug

print-%:
	@echo '$($*)'

.PHONY: lint
lint: ## Source-header lint (the header-check target); no C++ static analysis (clang-tidy) runs yet
	$(PYTHON) $(HEADER_CHECKER) --mode tracked --strict

.PHONY: test-unit
test-unit: build ## Unit tests: this repository's CTest tests named *_unit, *_hygiene or *_consistency, then the unit tests of its Python tools
	$(CTEST_DEBUG) -R '$(UNIT_TESTS)'
	@$(MAKE) --no-print-directory readme-test commit-tests status-tests make-targets-test integration-manifest-test

.PHONY: test-integration
test-integration: build ## Integration tests: this repository's CTest tests named *_integration, *_system or *_sanity
	$(CTEST_DEBUG) -R '$(INTEGRATION_TESTS)'

# Leaves out Core's own tests: building them takes a third of the time, and KritvaOS CI runs them.
.PHONY: test-light
test-light: ## Debug build and this repository's CTest tests, without Core's own (what the light check in CI runs; writes build/light)
	@test -f core/CMakeLists.txt || { echo "[test-light] The core submodule is not checked out. Run: make submodules"; exit 1; }
	cmake --preset debug -B build/light
	cmake --build build/light --target tests/all examples/all
	ctest --test-dir build/light --output-on-failure --no-tests=error --parallel 4 -E '^kritva_core_'

.PHONY: test-regression
test-regression: ## Regression tests (NOT_IMPLEMENTED: exits 3; no regression inventory or golden data exist here)
	$(call not_implemented,test-regression)

.PHONY: test-sense-motion
test-sense-motion: ## Sense-to-Motion simulation harness (set KRITVA_SENSE_DIR and KRITVA_MOTION_DIR to the pinned checkouts)
	python3 -m unittest discover -s tests/python/sense_motion -p 'test_*.py' -v

.PHONY: e2e
e2e: test-sense-motion ## First simulated slice, Sense to Motion: another name for test-sense-motion (set KRITVA_SENSE_DIR and KRITVA_MOTION_DIR to the pinned checkouts)

.PHONY: make-targets-test
make-targets-test: ## Check that the gate targets run real checks or exit 3 (tests/make_targets)
	@$(PYTHON) -m unittest discover -s tests/make_targets

.PHONY: test
test: ## All tests: the whole CTest suite (Core and this repository), the Python tool tests and the Sense-to-Motion harness; reports each and fails if any fails (the harness needs KRITVA_SENSE_DIR and KRITVA_MOTION_DIR)
	@fail=""; \
	for step in $(TEST_STEPS); do \
	  echo ""; echo "[test] >>> $$step"; \
	  if $(MAKE) --no-print-directory $$step; then :; else fail="$$fail $$step"; fi; \
	done; \
	echo ""; \
	if [ -n "$$fail" ]; then echo "[test] FAILED:$$fail"; exit 1; fi; \
	echo "[test] All test steps passed."

.PHONY: acceptance
acceptance: ## Acceptance gate (NOT_IMPLEMENTED: exits 3; acceptance is decided in kritva-program, no automated criteria run here)
	$(call not_implemented,acceptance)

.PHONY: docs-check
docs-check: ## README structure and relative links (the check-readme target); other Markdown files are not checked
	@$(MAKE) --no-print-directory check-readme

PREFLIGHT_STEPS += make-targets-test

##@ Git
.PHONY: git_sync
git_sync: ## Switch to main, fast-forward from origin, prune, delete merged local branches
	@git switch main
	@git pull --ff-only --prune
	@git branch --format='%(refname:short)' | grep -vx main | xargs -r git branch -d
	@git log --oneline -3

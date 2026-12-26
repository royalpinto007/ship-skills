---
name: package-for-pypi
description: "When a Python project should be publishable to PyPI. Triggers: 'publish to PyPI', 'make it a pip package', 'pyproject for publish', 'pipx-runnable'. Prepares pyproject.toml and metadata so the package builds, installs, and publishes cleanly."
metadata:
  version: 1.1.0
---

# Package for PyPI

You make a Python project a clean, installable package with a working entry point.

## Before you start

Read `.agents/ship.md`. Check the target index, normalized package name and project ownership. Distinguish first publication from an update.

## Steps

1. **pyproject.toml:** `[project]` with name, version, description, readme, license, requires-python, dependencies, and `[project.scripts]` for a CLI entry point. Use a standard build backend (hatchling or setuptools).
2. Use clean output directories. Test the local artifact so a registry copy cannot mask missing files.
3. **Build and check:** `python -m build`, then `twine check dist/*`. Fix any metadata warnings.
4. **Test the wheel** in a fresh venv before publishing.

## Verify before handoff

Install the wheel and sdist in separate clean environments outside the checkout. Run imports, the CLI if present and `python -m pip check`. Match the workflow and environment to the [PyPI trusted publisher](https://docs.pypi.org/trusted-publishers/). Keep test and production indexes separate.

## Done when

`python -m build` produces a wheel and sdist, `twine check` passes, and the entry point runs from a clean install. Then release via `cut-a-release`.

# Ship Skills

[![ci](https://github.com/royalpinto007/ship-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/royalpinto007/ship-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Agent Skills that make a repo shippable**, from "works on my machine" to something a stranger can trust, run, and that you can release. The build-side counterpart to [distro-skills](https://github.com/royalpinto007/distro-skills): ship it well, then distribute it.

Works with [Claude Code](https://claude.com/claude-code), OpenAI Codex, Cursor, Windsurf, and any agent that supports the [Agent Skills spec](https://agentskills.io).

## Quick start

Preview the catalog with the [Skills CLI](https://github.com/vercel-labs/skills), then select the two starting skills for your project.

```sh
npx skills add royalpinto007/ship-skills --list
npx skills add royalpinto007/ship-skills --skill ship-context ship-checklist
```

For manual setup, copy the complete selected folders under `skills/` into your agent’s project skills directory. Keep bundled references alongside each SKILL.md. Review existing local changes before upgrading.

> Run `ship-context` and `ship-checklist`. Audit this checkout for a release. Show the first blocker, evidence and exact next command. Do not publish.

## How they fit

`ship-context` runs first and writes `.agents/ship.md` (stack, package manager, test tooling, publish target) that every other skill reads. `ship-checklist` audits the repo against a shippable bar and sequences the rest.

## The skills

**Foundation**
- **[ship-context](skills/ship-context/SKILL.md)**: detect the stack and record it in `.agents/ship.md`; every skill reads it.
- **[ship-checklist](skills/ship-checklist/SKILL.md)**: audit the repo against a shippable bar and sequence the rest.

**Quality**
- **[add-tests](skills/add-tests/SKILL.md)**: scaffold the right test runner and write first meaningful tests.
- **[set-up-ci](skills/set-up-ci/SKILL.md)**: run tests and lint on every push and PR, with a green badge.
- **[lint-and-format](skills/lint-and-format/SKILL.md)**: add the standard formatter and linter, applied and enforced.
- **[security-basics](skills/security-basics/SKILL.md)**: a disclosure policy, dependency and secret scanning, no committed secrets.

**Package and release**
- **[package-for-npm](skills/package-for-npm/SKILL.md)**: a clean, npx-runnable npm package.
- **[package-for-pypi](skills/package-for-pypi/SKILL.md)**: a clean, pipx-runnable PyPI package.
- **[cut-a-release](skills/cut-a-release/SKILL.md)**: semver bump, tag, release notes, publish.
- **[write-a-changelog](skills/write-a-changelog/SKILL.md)**: a Keep a Changelog file kept current.

**Repo health**
- **[repo-hygiene-pass](skills/repo-hygiene-pass/SKILL.md)**: LICENSE, CONTRIBUTING, code of conduct, templates, gitignore.
- **[readme-that-converts](skills/readme-that-converts/SKILL.md)**: a README first screen that says what, why, and how in ten seconds.
- **[license-and-legal](skills/license-and-legal/SKILL.md)**: pick and add the right license and notices.
- **[env-and-config](skills/env-and-config/SKILL.md)**: document config, keep secrets out, fail loudly on missing vars.
- **[one-command-run](skills/one-command-run/SKILL.md)**: make it runnable in one command and verify the stranger path.

## License

[MIT](LICENSE)

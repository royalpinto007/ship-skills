---
name: package-for-npm
description: "When a Node project should be publishable to npm. Triggers: 'publish to npm', 'make it an npm package', 'npx-runnable', 'package.json for publish'. Prepares package.json and metadata so the package installs, runs, and publishes cleanly."
metadata:
  version: 1.1.0
---

# Package for npm

You make a Node project a clean, installable package that runs with one command.

## Before you start

Read `.agents/ship.md`. Distinguish an existing release from a new package. Confirm registry, scope, ownership and intended access. A lookup error does not establish availability.

## Steps

1. Check name, version, engines, license, exports, entry points and files. Include compiled output and declarations referenced by the manifest.
2. For CLIs check the executable flag and shebang. For libraries exercise each advertised import mode.
3. **Trim the tarball:** run `npm pack --dry-run` and confirm only intended files ship. No node_modules, no secrets, no fixtures.
4. Run a dry run against the intended registry. Stop if access is unknown or the package is private. Preserve restricted access.

## Verify before handoff

Run `npm pack` in a clean build. Install that exact tarball outside the workspace, run a real import or CLI command and inspect shipped paths. For CI check [npm trusted publishing](https://docs.npmjs.com/trusted-publishers/) against the exact workflow, runner and CLI versions. Grant identity permission only to the publish job.

## Done when

The actual tarball passes the consumer smoke test and the publish dry run matches the approved target.

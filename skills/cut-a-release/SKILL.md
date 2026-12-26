---
name: cut-a-release
description: "When the user wants to ship a version. Triggers: 'cut a release', 'publish a version', 'tag a release', 'release it'. Bumps the version with semver, tags, writes release notes, and publishes to the registry."
metadata:
  version: 1.1.0
---

# Cut a Release

You turn the current state into a real, versioned release people can install.

## Before you start

Read `.agents/ship.md`. CI must be green and the changelog current (`write-a-changelog`).

## Steps

1. **Choose the version by semver:** patch for fixes, minor for backward-compatible features, major for breaking changes. From 0.x, breaking changes bump the minor.
2. Prepare the version change using the repo’s version source. Run checks on the final release commit. Identify any tag, release or merge that triggers publishing.
3. **Release notes:** from the changelog's unreleased section, write a short GitHub release: the headline change, then bullets. Link the diff.
4. Confirm authorization for the exact version, visibility and destination before pushing a release trigger. Use one publisher. If CI owns publishing, observe that run and never upload a second time.
5. **Verify:** install the published version fresh and confirm it runs.

## Verify before handoff

Record commit, tag, artifact digest, registry URL and smoke result. On partial failure compare existing artifacts before any retry. Never move a published tag. For services define the rollback revision, migration limits and health threshold before rollout.

## Done when

A `vX.Y.Z` tag and GitHub release exist, the package is live on the registry (if any), and a clean install of that version works.

---
name: license-and-legal
description: "When a repo has no license or unclear terms. Triggers: 'add a license', 'which license', 'license and legal', 'can people use this'. Helps pick and add the right license plus any third-party notices."
metadata:
  version: 1.1.0
---

# License and Legal

Code with no license is all-rights-reserved by default, nobody can legally use it. You fix that deliberately.

## Before you start

Read `.agents/ship.md` and ask the user's intent: maximum adoption, or copyleft.

## Steps

1. Confirm ownership and the maintainer’s explicit license choice. If unclear, leave licensing pending. Never change usage rights by default.
2. **Add `LICENSE`** with the correct year and author, and set the `license` field in package metadata to match.
3. **Third-party:** if you vendored or heavily adapted others' code, keep their notices and add a NOTICE or credits section.
4. State the license in the README.

## Verify before handoff

Compare source, packaged notices and registry metadata. Flag third-party fonts, fixtures, models and assets with unknown redistribution rights for owner review.

## Done when

A `LICENSE` file exists, the package metadata matches, and any third-party obligations are honoured.

# Contributing

New skills and improvements welcome.

1. Each skill is a folder under `skills/` with a `SKILL.md` (frontmatter: name, description with triggers, version; then the instructions).
2. Keep skills focused, honest, and stack-aware; tailor to the repo, never paste generic boilerplate.
3. One clear `## Done when` check per skill.

Adding one good skill is a great first PR.

## Check a change

In a Python virtual environment, run

```sh
python -m pip install -r scripts/requirements.txt
python -m unittest discover -s scripts
python scripts/validate_skills.py
npx skills add . --list
```

Link every skill from the README. Check the [Agent Skills specification](https://agentskills.io/specification). Exercise a positive case and a case where the agent should stop. Record actual results separately from expected behavior.

"""Check Agent Skills metadata, documentation and bundled references offline."""
import re
import sys
from pathlib import Path

import yaml


def validate(root):
    errors = []
    catalog = (root / "README.md").read_text(encoding="utf-8")
    names = set()
    for folder in sorted((root / "skills").iterdir()):
        if not folder.is_dir():
            continue
        name = folder.name
        names.add(name)
        try:
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            match = re.fullmatch(r"---\n(.*?)\n---\n(.+)", text, re.S)
            if not match:
                raise ValueError("missing frontmatter or body")
            header = yaml.safe_load(match[1])
            if not isinstance(header, dict) or header.get("name") != name:
                raise ValueError("name must match folder")
            if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
                raise ValueError("invalid skill name")
            desc = header.get("description")
            if not isinstance(desc, str) or not 1 <= len(desc.strip()) <= 1024:
                raise ValueError("invalid description")
            meta = header.get("metadata")
            if not isinstance(meta, dict) or not re.fullmatch(
                r"\d+\.\d+\.\d+", str(meta.get("version", ""))
            ):
                raise ValueError("expected metadata.version in X.Y.Z form")
            if len(match[2].strip()) < 80:
                raise ValueError("missing instructions")
            if f"[{name}](skills/{name}/SKILL.md)" not in catalog:
                raise ValueError("missing README entry")
            for ref in re.findall(r"(?<![\w/])references/[\w./-]+\.md", match[2]):
                if not (folder / ref).is_file():
                    errors.append(f"{name}: missing {ref}")
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{name}: {exc}")
    if not names:
        errors.append("empty catalog")
    for missing in set(re.findall(r"\]\(skills/([^/]+)/SKILL.md\)", catalog)) - names:
        errors.append(f"missing folder: {missing}")
    return errors


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    problems = validate(root)
    if problems:
        sys.exit("\n".join(problems))
    print("Validated", len(list(root.glob("skills/*/SKILL.md"))), "skills")

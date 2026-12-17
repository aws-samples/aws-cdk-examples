#!/usr/bin/env python3
"""Keep the language README tables in sync with the example folders.

Usage (from anywhere):
  scripts/list-examples-in-readmes.py          append a row for every unlisted example
  scripts/list-examples-in-readmes.py --check  exit 1 and list the unlisted examples

An example is a top-level folder under <language>/. It counts as listed when
the language README links to it or to anything below it.
Descriptions come from the first prose paragraph of the example's README.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ["typescript", "python", "java", "csharp", "go"]
SKIP = {"node_modules", "test-utils"}
BASE = "https://github.com/aws-samples/aws-cdk-examples/tree/master"
LANG_TITLES = {"csharp": ".NET", "go": "Go"}
MAX_DESC = 160
TODO = "TODO: add a description"
BAD_START = re.compile(r"\d+\.|[{\[(]|python3?\b|npm\b|I'm\b|What's\b|To build\b|The /|prerequisites|The cdk\.json|This is a blank|This will install|If using|In short|Deploying without|pip3?\b|cdk |This project is intended|With the default|The lambda|\*\*|The instance|To deploy|Run |aws |This is an example of a CDK program written in \w+\.\s*$|This sample application show", re.I)
PROSE_SKIP = (">", "!", "<", "|", "```", "$", "1.", "- ", "* ")


def examples(lang):
    return sorted(
        p.name for p in (ROOT / lang).iterdir()
        if p.is_dir() and p.name not in SKIP and not p.name.startswith(".")
    )


def listed(lang, readme_text):
    return set(re.findall(rf"/{lang}/([^/)#\s]+)", readme_text))


def description(lang, name):
    readme = ROOT / lang / name / "README.md"
    if not readme.exists():
        return ""
    text = re.sub(r"<!--.*?-->", "", readme.read_text(encoding="utf-8"), flags=re.S)
    title, para, desc = None, [], None
    for line in text.splitlines() + [""]:
        s = line.strip()
        if s and not s.startswith("#") and not re.fullmatch(r"[=\-*_]{3,}", s) and not s.startswith(PROSE_SKIP):
            para.append(s.rstrip("\\").strip())
            continue
        if s.startswith("#"):
            title = title or s.lstrip("# ").strip()
        joined = " ".join(para)
        para = []
        # a usable description is a real sentence, not "prerequisites:" or a bare title
        if len(joined) >= 30 and not joined.endswith(":") and not BAD_START.match(joined):
            desc = joined
            break
    if not desc or " " not in desc:  # a one-word title is no description
        return ""
    desc = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", desc)  # drop links
    desc = desc.replace("|", "/").replace("`", "")
    if len(desc) > MAX_DESC:
        cut = desc[:MAX_DESC]
        stop = cut.rfind(". ")
        desc = cut[: stop + 1] if stop > 40 else cut.rsplit(" ", 1)[0] + "..."
    return desc


def main():
    check = "--check" in sys.argv
    missing_total = 0
    for lang in LANGS:
        readme = ROOT / lang / "README.md"
        text = readme.read_text(encoding="utf-8") if readme.exists() else None
        missing = [e for e in examples(lang) if text is None or e not in listed(lang, text)]
        missing_total += len(missing)
        for e in missing:
            print(f"{lang}/{e}")
        if check or not missing:
            continue
        rows = "".join(
            f"| [{e}]({BASE}/{lang}/{e}/) | {description(lang, e) or TODO} |\n" for e in missing
        )
        if text is None:
            title = LANG_TITLES.get(lang, lang.capitalize())
            text = (
                f"# {title} Examples\n\nThis section contains all the CDK code examples written in {title}.\n\n"
                "## Table of Contents\n\n| Example | Description |\n|---------|-------------|\n"
            )
        else:
            text = text.rstrip("\n") + "\n"
        readme.write_text(text + rows, encoding="utf-8")
    if check and missing_total:
        sys.exit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Validate a PromptWaves submission PR.

Usage: validate.py <pr_files.json> <pr_author>
Prints a Markdown report. Exits 1 if any check fails.
"""
import json
import re
import sys

# GitHub usernames of maintainers. Their PRs (repo upkeep) skip the checks.
MAINTAINERS = {"vedanthk-engr"}

REQUIRED_HEADINGS = [
    "## Participant",
    "## Project",
    "### Problem",
    "### Approach",
    "### Tech stack",
    "## My contribution",
    "## What I learned",
]
ALLOWED_ASSET_EXT = (".png", ".jpg", ".jpeg", ".gif", ".webp")
SECRET_PATTERNS = [
    r"sk-[A-Za-z0-9_-]{20,}",          # OpenAI / Anthropic style keys
    r"AKIA[0-9A-Z]{16}",               # AWS access key
    r"ghp_[A-Za-z0-9]{30,}",           # GitHub token
    r"AIza[0-9A-Za-z_-]{30,}",         # Google API key
    r"xox[baprs]-[A-Za-z0-9-]{10,}",   # Slack token
]


def main() -> int:
    files = json.load(open(sys.argv[1]))
    author = sys.argv[2]
    errors, warnings = [], []

    if author.lower() in {m.lower() for m in MAINTAINERS}:
        print("### ✅ Maintainer PR: submission checks skipped.")
        return 0

    folder = f"submissions/{author}/".lower()
    readme_path = f"submissions/{author}/README.md".lower()

    # 1. Only the author's own folder may change.
    outside = [f["filename"] for f in files if not f["filename"].lower().startswith(folder)]
    if outside:
        errors.append(
            f"Files outside your folder `submissions/{author}/` were changed. "
            "Only edit your own folder (its name must match your GitHub username exactly):\n"
            + "\n".join(f"  - `{p}`" for p in outside)
        )

    # 2. README must exist in the folder.
    readme = next(
        (f for f in files if f["filename"].lower() == readme_path and f["status"] != "removed"),
        None,
    )
    if readme is None:
        errors.append(f"`submissions/{author}/README.md` was not found in this PR.")
    else:
        text = readme["content"] or ""

        # 3. All required sections, each with some content.
        for h in REQUIRED_HEADINGS:
            if h not in text:
                errors.append(f"Missing section `{h}`.")
        sections = re.split(r"^#{2,3} .*$", text, flags=re.M)[1:]
        clean = lambda s: re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()
        if any(len(clean(s)) < 15 for s in sections):
            errors.append("At least one section is empty or too short. Fill in every section.")

        # 4. Template leftovers.
        if "<!--" in text:
            errors.append("Template instruction comments (`<!-- ... -->`) are still present. Delete them.")
        leftovers = re.findall(r"<(Project name|Your name|your-github-username|Team name[^>]*|link[^>]*)>", text)
        if leftovers:
            errors.append("Placeholders were not replaced: " + ", ".join(f"`<{x}>`" for x in set(leftovers)))

        # 5. GitHub handle and repo link.
        if f"@{author}".lower() not in text.lower():
            errors.append(f"The Participant section should list your GitHub handle `@{author}`.")
        if not re.search(r"https?://\S+", text):
            errors.append("Add a link to your project repository.")

        # 6. Contribution section length.
        m = re.search(r"## My contribution(.*?)(^## |\Z)", text, flags=re.S | re.M)
        if m and len(clean(m.group(1)).split()) < 30:
            warnings.append("`My contribution` is quite short (under 30 words). Reviewers may ask for more detail.")

        # 7. Secrets.
        for p in SECRET_PATTERNS:
            if re.search(p, text):
                errors.append("Something that looks like an API key or token was found. Remove it and rotate the key.")
                break

    # 8. Other files: only images in assets/.
    for f in files:
        name = f["filename"].lower()
        if not name.startswith(folder) or name == readme_path:
            continue
        if name.endswith(".env") or "/.env" in name:
            errors.append(f"`{f['filename']}`: never commit `.env` files.")
        elif not (name.startswith(folder + "assets/") and name.endswith(ALLOWED_ASSET_EXT)):
            errors.append(f"`{f['filename']}`: only `README.md` and images in `assets/` are allowed.")

    if errors:
        print("### ❌ Submission check failed\n")
        print("\n".join(f"- {e}" for e in errors))
        if warnings:
            print("\n**Notes:**\n" + "\n".join(f"- {w}" for w in warnings))
        print("\nFix these, push to the same branch, and the check will run again.")
        return 1

    print("### ✅ Submission format looks good\n")
    if warnings:
        print("**Notes:**\n" + "\n".join(f"- {w}" for w in warnings) + "\n")
    print("A maintainer will review the content next.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

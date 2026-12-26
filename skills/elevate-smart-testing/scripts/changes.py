#!/usr/bin/env python3
"""Report local Git change scope as JSON without fetching, staging, or running tests."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def git(repo, *args, optional=False):
    result = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(repo), *args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if result.returncode:
        if optional and result.returncode == 1:
            return None
        raise ValueError(os.fsdecode(result.stderr).strip() or "Git could not resolve the requested comparison")
    return result.stdout


def text(repo, *args, optional=False):
    value = git(repo, *args, optional=optional)
    return None if value is None else os.fsdecode(value).rstrip("\n")


def default_ref(repo):
    upstream = text(repo, "symbolic-ref", "--quiet", "refs/remotes/origin/HEAD", optional=True)
    if upstream:
        return upstream
    for namespace in ("refs/remotes/origin", "refs/heads"):
        found = [f"{namespace}/{name}" for name in ("main", "master")
                 if git(repo, "show-ref", "--verify", "--quiet", f"{namespace}/{name}", optional=True) is not None]
        if found:
            return found[0] if len(found) == 1 else None
    return None


def changes(directory, base):
    repo = Path(text(directory, "rev-parse", "--show-toplevel"))
    head = text(repo, "rev-parse", "--verify", "--quiet", "HEAD", optional=True)
    warnings = []
    if base is None and head:
        base = default_ref(repo)
    comparison = None
    if base is not None:
        if not head:
            raise ValueError("No commit exists at HEAD to compare with the requested base.")
        revision = text(repo, "rev-parse", "--verify", "--end-of-options", base + "^{commit}")
        comparison = text(repo, "merge-base", head, revision)
    elif head:
        warnings.append("No unique default base. Only local edits are listed. Supply --base REF for branch commits.")
    else:
        warnings.append("No commits yet. Only staged, unstaged and untracked files are available.")

    def paths(*args):
        return sorted(os.fsdecode(name) for name in git(repo, *args).split(b"\0") if name)

    diff = ("diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--name-only", "-z")
    groups = {
        "committed": paths(*diff, comparison, head, "--") if comparison else [],
        "staged": paths(*diff, "--cached", "--"),
        "unstaged": paths(*diff, "--"),
        "untracked": paths("ls-files", "--others", "--exclude-standard", "-z", "--"),
    }
    if set(groups["staged"]).intersection(groups["unstaged"]):
        warnings.append("Some staged paths have additional working edits. Local tests see the working copy.")
    return {"head": head, "base_ref": base, "merge_base": comparison,
            "paths": sorted(set().union(*groups.values())), "groups": groups, "warnings": warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--repo", default=".", help="Directory inside the Git worktree")
    parser.add_argument("--base", help="Compare from the common ancestor with this ref or revision")
    args = parser.parse_args()
    try:
        report = changes(args.repo, args.base)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Cannot determine change scope: {error}\n")
    json.dump(report, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()

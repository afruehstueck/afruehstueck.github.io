"""Generate the Jekyll lookup for when each paper was first added to Git."""

import json
from datetime import datetime, timezone
from pathlib import Path
from subprocess import check_output


def main():
    root = Path(__file__).resolve().parents[1]
    shallow = check_output(
        ["git", "rev-parse", "--is-shallow-repository"], cwd=root, text=True
    ).strip()
    if shallow == "true":
        raise SystemExit("Paper creation dates require a full Git checkout.")

    creation_dates = {}
    for paper in sorted((root / "_papers").rglob("*.md")):
        path = paper.relative_to(root).as_posix()
        # Follow renames, but treat a copy of an earlier paper as a new entry.
        added_at = check_output(
            ["git", "log", "-1", "--follow", "--diff-filter=AC", "--format=%at", "--", path],
            cwd=root,
            text=True,
        ).strip()
        if added_at:
            created = datetime.fromtimestamp(int(added_at), timezone.utc)
            creation_dates[path] = created.isoformat()

    data_file = root / "_data" / "paper_creation.json"
    data_file.parent.mkdir(exist_ok=True)
    data_file.write_text(json.dumps(creation_dates, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

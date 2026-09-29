import os
from pathlib import Path

import gitlab


GITLAB_URL = "https://gitlab.com"
#GITLAB_TOKEN = os.environ.get("GITLAB_TOKEN")
GITLAB_TOKEN = 'glpat-Jg_4yQFg6OQRSNZWgrbIRmM6MQpvOjEKdTo0eThiMw8.01.170e83d08'
TEAM_NAME = "ingest"
OUTPUT_FILE = Path(__file__).resolve().parent / "ingest_repositories.txt"


def main():
    if not GITLAB_TOKEN:
        raise SystemExit("Error: GITLAB_TOKEN environment variable not set")

    gl = gitlab.Gitlab(url=GITLAB_URL, private_token=GITLAB_TOKEN)
    groups = gl.groups.list(search=TEAM_NAME, all=True)
    target_group = next(
        (group for group in groups if group.name.lower() == TEAM_NAME.lower()),
        None,
    )

    if target_group is None:
        raise SystemExit(f"No exact match found for group name {TEAM_NAME}")

    projects = target_group.projects.list(include_subgroups=True, all=True)
    repo_names = sorted({project.name for project in projects}, key=str.lower)

    with OUTPUT_FILE.open("w", encoding="utf-8") as output:
        for repo_name in repo_names:
            output.write(f"{repo_name}\n")

    print(f"Wrote {len(repo_names)} repository names to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

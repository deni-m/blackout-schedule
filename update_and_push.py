#!/usr/bin/env python3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent
PUBLISHED_FILES = ["dtek_schedule.html", "dtek_schedule_all.html", "dtek_schedule_data.json"]


def run(*command, check=True):
    return subprocess.run(command, cwd=REPO, check=check, timeout=300).returncode


def has_staged_changes():
    return run("git", "diff", "--cached", "--quiet", check=False) != 0


def main():
    # "theirs" means the replayed local commits: freshly generated pages win over remote ones.
    run("git", "pull", "--rebase", "--autostash", "-X", "theirs")
    run(sys.executable, "blackout_shedule.py", "--no-browser")
    run("git", "add", *PUBLISHED_FILES)
    if has_staged_changes():
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        run("git", "commit", "-m", f"Update DTEK schedule - {timestamp}")
    run("git", "push")


if __name__ == "__main__":
    main()

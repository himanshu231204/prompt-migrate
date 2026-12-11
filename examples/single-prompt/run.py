"""Walk a one-prompt project through the core PromptMigrate lifecycle.

    python examples/single-prompt/run.py [PROJECT_DIR]

PROJECT_DIR must not exist yet; without it, a temporary directory is used and removed afterwards. This script only
reads its own drafts/ folder, and it works the same on Windows, Linux and macOS. It needs promptmigrate importable,
for example after `pip install -e .` from the repository root.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pm(project: Path, *args: str) -> None:
    """Run one promptmigrate command, echo it and its output, and stop the walkthrough if it fails."""
    print(f"$ promptmigrate {' '.join(args)}", flush=True)
    result = subprocess.run([sys.executable, "-m", "promptmigrate", "--project", str(project), *args],
                            capture_output=True, text=True)
    print(result.stdout, end="", flush=True)
    print(result.stderr, end="", file=sys.stderr, flush=True)
    if result.returncode != 0:
        sys.exit(result.returncode)


def walkthrough(project: Path) -> None:
    drafts = project / ".promptmigrate" / "drafts"

    pm(project, "init")
    # Replace the starter draft with this example's prompt: a new system message plus temperature 0.2
    # instead of the starter's 0, so `diff` shows a visible change and not only reworded text.
    shutil.copyfile(HERE / "drafts" / "assistant.json", drafts / "assistant.json")
    pm(project, "diff")
    pm(project, "revision", "-m", "add the assistant prompt")
    pm(project, "upgrade", "--env", "dev")
    pm(project, "check", "--env", "dev")
    pm(project, "get", "assistant", "--env", "dev")
    pm(project, "downgrade", "--env", "dev")
    pm(project, "current", "--env", "dev")


def main(argv: list[str]) -> None:
    if len(argv) > 1:
        project = Path(argv[1])
        if project.exists():
            sys.exit(f"Error: {project} already exists; pass a new directory (the walkthrough starts with init).")
        project.mkdir(parents=True)
        walkthrough(project)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            walkthrough(Path(tmp))


if __name__ == "__main__":
    main(sys.argv)

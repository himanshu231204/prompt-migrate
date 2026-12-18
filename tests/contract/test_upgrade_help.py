"""Contract for the target argument in upgrade and downgrade help."""

from __future__ import annotations

import pytest

from promptmigrate import cli


@pytest.mark.parametrize(
    ("command", "default"),
    [("upgrade", "head"), ("downgrade", "-1")],
)
def test_help_explains_migration_targets(project, capsys, command: str, default: str) -> None:
    with pytest.raises(SystemExit) as exc:
        cli.main(["--project", str(project), command, "--help"])

    out, err = capsys.readouterr()
    assert exc.value.code == 0 and err == ""
    help_text = " ".join(out.split())
    assert f"default: {default}" in help_text
    assert "revision id" in help_text
    assert "-1" in help_text and "base" in help_text
    if command == "upgrade":
        assert "downgrade" in help_text

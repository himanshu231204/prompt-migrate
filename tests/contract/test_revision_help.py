"""Contract for revision help before a user writes a migration."""

from __future__ import annotations

import pytest

from promptmigrate import cli


def test_revision_help_explains_message_and_no_op(project, capsys) -> None:
    with pytest.raises(SystemExit) as exc:
        cli.main(["--project", str(project), "revision", "--help"])

    out, err = capsys.readouterr()
    assert exc.value.code == 0 and err == ""
    help_text = " ".join(out.lower().split())
    assert "-m" in help_text and "--message" in help_text
    assert "required" in help_text and "non-empty" in help_text
    assert "draft changes" in help_text
    assert "exit code 3" in help_text

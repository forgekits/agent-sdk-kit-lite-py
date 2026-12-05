from pathlib import Path

import pytest

from agent_kit_lite.cli import main

Capture = pytest.CaptureFixture[str]


@pytest.fixture(autouse=True)
def _no_key_no_dotenv(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)  # no .env here
    for name in (
        "ANTHROPIC_API_KEY",
        "AGENT_MODEL",
        "AGENT_MAX_TURNS",
        "AGENT_MAX_BUDGET_USD",
        "NOTES_DIR",
        "LOG_LEVEL",
    ):
        monkeypatch.delenv(name, raising=False)


def test_no_prompt_is_a_usage_error(capsys: Capture) -> None:
    assert main([]) == 2
    assert "Usage: agent-kit" in capsys.readouterr().err


def test_help_exits_zero() -> None:
    assert main(["--help"]) == 0
    assert main(["-h"]) == 0


def test_unknown_option_is_a_usage_error(capsys: Capture) -> None:
    assert main(["-x"]) == 2
    assert "Unknown option" in capsys.readouterr().err


def test_missing_key_is_a_config_error(capsys: Capture) -> None:
    assert main(["hello"]) == 2
    assert "ANTHROPIC_API_KEY is not set" in capsys.readouterr().err


def test_invalid_config_is_a_config_error(monkeypatch: pytest.MonkeyPatch, capsys: Capture) -> None:
    monkeypatch.setenv("LOG_LEVEL", "loud")
    assert main(["hello"]) == 2
    assert "LOG_LEVEL" in capsys.readouterr().err


def test_double_dash_allows_a_prompt_that_starts_with_a_dash(capsys: Capture) -> None:
    assert main(["--", "-5 + 3"]) == 2  # accepted as a prompt, then stopped by the key guard
    assert "ANTHROPIC_API_KEY is not set" in capsys.readouterr().err


def test_unreadable_dotenv_is_a_config_error(tmp_path: Path, capsys: Capture) -> None:
    (tmp_path / ".env").write_text("LOG_LEVEL=warn\n", encoding="utf-16")
    assert main(["hello"]) == 2
    assert "Save the file as UTF-8" in capsys.readouterr().err

"""End-to-end integration tests for CLI and MCP stdio server."""

from __future__ import annotations

import io
import json

import pytest

from shadowcards.cli import main as cli_main
from shadowcards.mcp_server import PROTOCOL_VERSION, run_stdio_server


def test_integration_cli_all_subcommands(capsys: pytest.CaptureFixture[str]) -> None:
    assert cli_main(["shadow-twin", "--thesis", "Ship daily"]) == 0
    assert json.loads(capsys.readouterr().out)["challenge_count"] == 3

    assert cli_main(["dialectic", "--thesis", "Speed", "--antithesis", "Safety"]) == 0
    assert "synthesis_vector" in json.loads(capsys.readouterr().out)

    assert cli_main(["fluctuation", "--prompt", "Cut toil", "--seed", "7"]) == 0
    assert len(json.loads(capsys.readouterr().out)["cards"]) == 3

    assert (
        cli_main(["perspective", "--proposal", "Auto-merge PRs", "--roles", "customer,security"])
        == 0
    )
    assert json.loads(capsys.readouterr().out)["role_count"] == 2

    assert cli_main(["session", "--thesis", "Move to SQLite"]) == 0
    assert "perspective_mirror" in json.loads(capsys.readouterr().out)

    assert cli_main(["verify-license"]) == 0
    assert json.loads(capsys.readouterr().out)["valid"] is True


def test_integration_mcp_stdio_session() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "sdc_full_session",
                "arguments": {"thesis": "Deprecate legacy API", "seed": 11},
            },
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)

    responses = [json.loads(line) for line in stdout.getvalue().splitlines() if line.strip()]
    assert len(responses) == 4
    assert responses[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert len(responses[2]["result"]["tools"]) >= 4
    payload = json.loads(responses[3]["result"]["content"][0]["text"])
    assert payload["shadow_twin"]["challenge_count"] == 3

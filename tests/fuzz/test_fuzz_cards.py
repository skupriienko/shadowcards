"""Fuzz and resilience tests for bwi-shadow-dialectic-cards."""
from __future__ import annotations

import io
import json

import pytest

from bwi_shadow_dialectic_cards.engine import (
    run_dialectical_collision,
    run_perspective_mirror,
    run_shadow_twin,
)
from bwi_shadow_dialectic_cards.mcp_server import MAX_STDIN_LINE_BYTES, run_stdio_server


def test_fuzz_whitespace_inputs_rejected() -> None:
    with pytest.raises(ValueError):
        run_shadow_twin("   \t\n ")
    with pytest.raises(ValueError):
        run_dialectical_collision("ok", "   ")
    with pytest.raises(ValueError):
        run_perspective_mirror("")


def test_fuzz_mcp_invalid_json_and_4mib_guard() -> None:
    oversized = "{" + ("x" * (MAX_STDIN_LINE_BYTES + 16)) + "}\n"
    stdin = io.StringIO("{bad\n" + oversized)
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)
    lines = [json.loads(line) for line in stdout.getvalue().splitlines() if line.strip()]
    assert len(lines) == 2
    assert lines[0]["error"]["code"] == -32700
    assert lines[1]["error"]["code"] == -32600


def test_fuzz_mcp_unknown_method() -> None:
    stdin = io.StringIO(json.dumps({"jsonrpc": "2.0", "id": 9, "method": "nope/foo"}) + "\n")
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)
    resp = json.loads(stdout.getvalue().strip())
    assert resp["error"]["code"] == -32601

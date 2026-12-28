"""Zero-dependency Stdio JSON-RPC 2.0 MCP Server (protocolVersion 2026-07-28)."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .engine import (
    draw_fluctuations,
    run_dialectical_collision,
    run_full_card_session,
    run_perspective_mirror,
    run_shadow_twin,
)
from .license_guard import verify_license_token

SERVER_NAME = "shadowcards-mcp"
SERVER_VERSION = "1.0.2"
PROTOCOL_VERSION = "2026-07-28"
MAX_STDIN_LINE_BYTES = 4_194_304

TOOLS: list[dict[str, Any]] = [
    {
        "name": "sdc_shadow_twin",
        "description": "Generate Jungian shadow-assumption challenges for a thesis.",
        "inputSchema": {
            "type": "object",
            "required": ["thesis"],
            "properties": {"thesis": {"type": "string"}, "count": {"type": "integer"}},
        },
    },
    {
        "name": "sdc_dialectic_collision",
        "description": "Synthesize thesis and antithesis cards into a falsifiable synthesis vector.",
        "inputSchema": {
            "type": "object",
            "required": ["thesis", "antithesis"],
            "properties": {"thesis": {"type": "string"}, "antithesis": {"type": "string"}},
        },
    },
    {
        "name": "sdc_fluctuation_draw",
        "description": "Draw seeded stochastic perturbation cards.",
        "inputSchema": {
            "type": "object",
            "required": ["prompt"],
            "properties": {
                "prompt": {"type": "string"},
                "seed": {"type": "integer"},
                "count": {"type": "integer"},
                "temperature": {"type": "number"},
            },
        },
    },
    {
        "name": "sdc_perspective_mirror",
        "description": "Evaluate proposal via #13 Perspective Mirror stakeholder role-inversion lenses.",
        "inputSchema": {
            "type": "object",
            "required": ["proposal"],
            "properties": {"proposal": {"type": "string"}, "roles": {"type": "array"}},
        },
    },
    {
        "name": "sdc_full_session",
        "description": "Run all four Synthesis Card Decks in one combined session.",
        "inputSchema": {
            "type": "object",
            "required": ["thesis"],
            "properties": {
                "thesis": {"type": "string"},
                "antithesis": {"type": "string"},
                "seed": {"type": "integer"},
                "roles": {"type": "array"},
            },
        },
    },
    {
        "name": "sdc_verify_license",
        "description": "Verify Community Seed or commercial HMAC-SHA256 license token.",
        "inputSchema": {"type": "object", "properties": {"token": {"type": "string"}}},
    },
]


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "sdc_shadow_twin":
        return run_shadow_twin(str(args["thesis"]), count=int(args.get("count", 3)))
    if name == "sdc_dialectic_collision":
        return run_dialectical_collision(str(args["thesis"]), str(args["antithesis"]))
    if name == "sdc_fluctuation_draw":
        return draw_fluctuations(
            str(args["prompt"]),
            seed=int(args.get("seed", 42)),
            count=int(args.get("count", 3)),
            temperature=float(args.get("temperature", 0.7)),
        )
    if name == "sdc_perspective_mirror":
        raw_roles = args.get("roles")
        roles = [str(r) for r in raw_roles] if isinstance(raw_roles, list) else None
        return run_perspective_mirror(str(args["proposal"]), roles=roles)
    if name == "sdc_full_session":
        raw_anti = args.get("antithesis")
        raw_roles = args.get("roles")
        roles = [str(r) for r in raw_roles] if isinstance(raw_roles, list) else None
        return run_full_card_session(
            str(args["thesis"]),
            antithesis=str(raw_anti) if raw_anti is not None else None,
            seed=int(args.get("seed", 42)),
            roles=roles,
        )
    if name == "sdc_verify_license":
        raw_tok = args.get("token")
        return verify_license_token(str(raw_tok) if raw_tok is not None else None)
    raise KeyError(f"Unknown tool {name!r}")


def handle_rpc_request(req: dict[str, Any]) -> dict[str, Any] | None:
    req_id = req.get("id")
    method = req.get("method")
    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = req.get("params") or {}
        try:
            payload = _call_tool(str(params.get("name", "")), dict(params.get("arguments") or {}))
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload)}],
                    "isError": False,
                },
            }
        except (KeyError, TypeError, ValueError, OSError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def run_stdio_server(stdin: TextIO | None = None, stdout: TextIO | None = None) -> None:
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        if len(line.encode("utf-8")) > MAX_STDIN_LINE_BYTES:
            resp: dict[str, Any] | None = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Request line exceeds 4 MiB guard"},
            }
        else:
            raw = line.strip()
            if not raw:
                continue
            try:
                req = json.loads(raw)
                resp = handle_rpc_request(req)
            except json.JSONDecodeError as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": str(exc)},
                }
        if resp is not None:
            out_stream.write(json.dumps(resp) + "\n")
            out_stream.flush()


def main() -> None:
    run_stdio_server()


if __name__ == "__main__":
    main()

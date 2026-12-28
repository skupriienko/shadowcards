# shadowcards

![Version](https://img.shields.io/badge/version-1.0.1-blue.svg) [![CI](https://github.com/skupriienko/shadowcards/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/shadowcards/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)


`shadowcards` is a deterministic, zero-runtime-dependency local verification engine with CLI and stdio MCP interfaces.

## The Problem: Unsurfaced Blind Spots Before Launch

Plans and architectures fail in production when blind spots and stakeholder objections are never surfaced before launch. `shadowcards` stress-tests proposals deterministically across four decks: Shadow Twin assumption challengers, Dialectical collisions, seeded Fluctuation perturbations, and Perspective Mirror role inversions.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

See below for `shadowcards` details and runnable verification examples.


### Python API (`examples/quickstart.py`)

```python
"""Quickstart example for shadowcards."""

from shadowcards import (
    draw_fluctuations,
    run_dialectical_collision,
    run_full_card_session,
    run_perspective_mirror,
    run_shadow_twin,
)


def main() -> None:
    twin = run_shadow_twin("Microservices always improve velocity.", count=2)
    assert "challenges" in twin or len(twin) > 0

    col = run_dialectical_collision("Ship weekly", "Freeze until 100% coverage")
    assert col

    fluct = draw_fluctuations("API gateway redesign", seed=42, count=2)
    assert fluct

    persp = run_perspective_mirror("Deprecate v1 endpoint", roles=["customer", "oncall"])
    assert persp

    session = run_full_card_session("Adopt Rust core", seed=42)
    assert session
    print("shadowcards quickstart passed:", list(session.keys()))


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
shadowcards --help
```

Available subcommands: `shadow-twin`, `dialectic`, `fluctuation`, `perspective`, `session`, `verify-license`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "shadowcards": {
      "command": "shadowcards-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `run_shadow_twin`, `run_dialectical_collision`, `draw_fluctuations`, `run_perspective_mirror`, `run_full_card_session`.
- `license_guard.py` — Offline token issuance and verification (`issue_offline_token`, `verify_license_token`).

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix


| Capability | Ad-Hoc Scripts / Prompts | General Agent Frameworks | `shadowcards` |
| :--- | :--- | :--- | :--- |
| Deterministic Offline Execution | Inconsistent | Often non-deterministic | Yes (local-first, repeatable) |
| Runtime Dependencies | Varies | Heavy SDK / LLM stacks | Zero external runtime deps |
| CI/CD Exit-Code Gate | Manual | Custom glue required | Built-in CLI + JSON output |
| Stdio MCP Integration | None | Adapter required | Native stdio JSON-RPC |
| Auditability & Spec Traceability | Low | Opaque | Explicit rules & FMEA docs |


## When NOT to Use

Do not use `shadowcards` as a replacement for security penetration testing or formal compliance audits.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.

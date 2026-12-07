# bwi-shadow-dialectic-cards

[![CI](https://github.com/skupriienko/bwi-shadow-dialectic-cards/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/bwi-shadow-dialectic-cards/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg)
![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-green.svg)
[![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

> Zero-dependency adversarial-review & ideation card engine: Shadow Twin assumption challenger, Dialectical Deck card-collision synthesizer, Fluctuation perturbation draw, and Perspective Mirror.

## Why It Exists

Confirmation bias blinds teams to hidden premises, unexamined stakeholder incentives, and brittle consensus. `bwi-shadow-dialectic-cards` provides four deterministic adversarial-review decks to surface shadow risks, collide opposing theses, inject controlled lateral perturbations, and invert stakeholder perspectives.

## First-Principles Architecture

- **`engine.py` & `models.py`**:
  - `run_shadow_twin` — Adversarial shadow-assumption challenger surfacing hidden premises and counter-theses.
  - `run_dialectical_collision` — Structured thesis + antithesis card-collision synthesis engine.
  - `draw_fluctuations` — Deterministic seeded (`random.Random(seed)`) temperature-scaled lateral disruption draw.
  - `run_perspective_mirror` — Stakeholder role-inversion deck (`customer`, `oncall`, `security`, `regulator`, `competitor`, `maintainer`).
  - `run_full_card_session` — Runs all four decks in a unified review session.
- **`cli.py` & `mcp_server.py`**: 6 CLI subcommands (`shadow-twin`, `dialectic`, `fluctuation`, `perspective`, `session`, `verify-license`) and 6 MCP tools.

## Installation

```bash
pip install "git+https://github.com/skupriienko/bwi-shadow-dialectic-cards.git"
```

## CLI Quickstart

```bash
bwi-shadow-dialectic-cards shadow-twin --thesis "Zero-downtime schema migration"
bwi-shadow-dialectic-cards perspective --proposal "Auto-merge dependency PRs" --role security
bwi-shadow-dialectic-cards session --topic "API v2 deprecation" --seed 42
```

## Python API Quickstart

```python
from bwi_shadow_dialectic_cards import run_perspective_mirror, run_shadow_twin

shadow = run_shadow_twin("Zero-downtime schema migration")
mirror = run_perspective_mirror("Auto-merge dependency PRs", role="security")
```

## MCP Server Configuration

Add `bwi-shadow-dialectic-cards-mcp` (`protocolVersion: 2026-07-28`) to any stdio-compatible MCP client:

```json
{
  "mcpServers": {
    "bwi-shadow-dialectic-cards": {
      "command": "bwi-shadow-dialectic-cards-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0** for open-source and **Community Seed** use (free for organizations with `<200` employees and `<$10M` annual revenue). See [`LICENSE`](LICENSE) and [`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md) for commercial SLA and enterprise licensing terms.

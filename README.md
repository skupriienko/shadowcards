# bwi-shadow-dialectic-cards

Zero-dependency Python 3.11+ BWI Card Decks engine consolidating four ideation and adversarial-review decks into a deterministic CLI and MCP server:

1. **Shadow Twin**: Adversarial Jungian shadow-assumption challenger that surfaces hidden premises, suppressed risks, and shadow counter-theses.
2. **Dialectical Deck**: Structured card-collision synthesis engine combining thesis and antithesis cards into an actionable synthesis vector.
3. **Fluctuation**: Controlled stochastic perturbation draw (`random.Random(seed)`) with temperature-scaled lateral disruption cards.
4. **Perspective Mirror (#13)**: Stakeholder role-inversion deck evaluating proposals from inverted incentive lenses (`customer`, `oncall`, `security`, `regulator`, `competitor`, `maintainer`).

## Verification

No third-party runtime dependencies (`dependencies = []`, Python `>=3.11`).

```bash
PYTHONPATH=src pytest -W error
ruff check .
mypy --strict src
```

## CLI & MCP Server (`2026-07-28`)

- CLI: `bwi-shadow-dialectic-cards {shadow-twin,dialectic,fluctuation,perspective,session,verify-license}`
- MCP: `bwi-shadow-dialectic-cards-mcp` (stdio JSON-RPC 2.0, 4 MiB guard, 6 tools)

## Licensing

Open-Core Dual-Contour Model: **Apache-2.0** ([`LICENSE`](LICENSE)) + **Common Paper Software License Agreement v1.0** ([`LICENSE-COMMERCIAL.md`](LICENSE-COMMERCIAL.md)).

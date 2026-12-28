# Architecture: `shadowcards` (v1.0.2)

`shadowcards` stress-tests blind spots in proposals and technical specifications using **four deterministic card decks**: **Shadow Twin** assumption challengers, **Dialectical** collisions, **seeded Fluctuation** draws, and **Perspective Mirror** role inversions. It runs strictly offline in zero-dependency Python (`>=3.11`) with CLI (`shadowcards`) and Stdio MCP (`shadowcards-mcp`) entrypoints.

## System Pipeline (ASCII Architecture)

```text
+-----------------------------------------------------------------------+
|  Entrypoints: CLI (`shadowcards`) | MCP (`shadowcards-mcp`) | SDK     |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 1: Proposal Input & Seeded RNG Normalization                   |
|  - Accepts proposal/spec text and explicit deterministic integer seed |
|  - Zero runtime dependencies (`dependencies = []`, stdlib only)       |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 2: Four Deterministic Card Decks (`src/shadowcards/`)          |
|    1. Shadow Twin        -> assumption challengers                    |
|    2. Dialectical        -> thesis/antithesis collisions              |
|    3. Seeded Fluctuation -> reproducible lateral-thinking draws       |
|    4. Perspective Mirror -> adversarial role inversions               |
+-----------------------------------------------------------------------+
                                   |
                                   v
+-----------------------------------------------------------------------+
|  Plane 3: Auditable Challenge Matrix (Deterministic JSON / CLI)       |
|  - Reproducible blind-spot report for RFCs, PRs, and pre-mortems      |
+-----------------------------------------------------------------------+
```

## Module Layout & Real Symbols

| Module Path | Responsibility | Key Symbols / Contracts |
| :--- | :--- | :--- |
| `src/shadowcards/cli.py` | CLI entrypoint (`shadowcards`) | `main()` — runs 4 deterministic stress-test decks |
| `src/shadowcards/mcp_server.py` | Stdio MCP server (`shadowcards-mcp`) | `main()` — JSON-RPC 2.0 local agent tool interface |
| `src/shadowcards/py.typed` | PEP 561 typing marker | Full `mypy --strict` coverage (`python_version = "3.11"`) |
| `LICENSE-COMMERCIAL.md` | Commercial licensing terms | Dual Apache-2.0 / commercial boundary |

## Core Correctness Invariants

1. **Seeded Reproducibility:** Given the same proposal text and integer seed, Fluctuation draws and deck outputs are 100% reproducible across runs and platforms.
2. **Four Distinct Lenses:** Separates assumption challenging (*Shadow Twin*), thesis-antithesis (*Dialectical*), lateral disruption (*Fluctuation*), and adversarial inversion (*Perspective Mirror*).
3. **Zero Runtime Dependencies:** `dependencies = []` in `pyproject.toml`; pure Python `>=3.11` stdlib.
4. **Zero-Egress Privacy:** Confidential specs and product proposals never leave local disk.
5. **Property & Mutation Hardened:** Tested with `hypothesis>=6.100.0`, `pytest -W error`, and `mutmut` targeting `src/shadowcards`.
6. **Strict Typing & Lint:** `mypy --strict` (`python_version = "3.11"`) and `ruff` (`line-length = 100`).

## End-to-End Execution Flow

1. **Ingest:** Receive proposal/spec text and optional deterministic seed via `shadowcards` CLI or `shadowcards-mcp`.
2. **Shadow Twin Pass:** Surface implicit assumptions paired with inversion challenges.
3. **Dialectical Collision:** Pair opposing framing forces to expose hidden trade-offs.
4. **Seeded Fluctuation Draw:** Sample lateral-thinking prompts reproducibly using the supplied seed.
5. **Perspective Mirror:** Invert stakeholder/adversary roles to uncover blind spots.
6. **Emit Report:** Output structured deterministic JSON or Markdown checklist for pre-mortem reviews.

## Typing, Quality & Verification Gates

- **Type Checking:** `mypy --strict` (`python_version = "3.11"`, `warn_return_any = true`, `warn_unused_configs = true`).
- **Linting & Style:** `ruff` (`line-length = 100`, `target-version = "py311"`).
- **Testing Matrix:** `pytest -W error` across `tests/test_*.py` plus `hypothesis>=6.100.0` and `mutmut`.
- **Compatibility:** POSIX Linux & macOS, Python 3.11, 3.12, and 3.13. Apache-2.0 + `LICENSE-COMMERCIAL.md` + `NOTICE`.

## Performance & Resource Profile

| Deck Operation | Complexity | Memory Profile | Network Egress |
| :--- | :---: | :---: | :---: |
| Shadow Twin challenge | `O(n)` input + fixed deck | Constant / bounded | None (0 bytes) |
| Dialectical collision | `O(d)` deck size | Constant | None (0 bytes) |
| Seeded Fluctuation draw | `O(k)` drawn cards | Constant | None (0 bytes) |
| Perspective Mirror | `O(r)` roles | Constant | None (0 bytes) |

## AIAG-VDA FMEA (Failure Modes & Effects Analysis)

| # | Failure Mode | Effect | S | O | D | RPN | Mitigation |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Unseeded randomness in Fluctuation deck | Non-reproducible CI review | 7 | 3 | 2 | 42 | Explicit seed parameter with determinism test |
| 2 | Empty proposal text passed | Generic/useless challenge | 5 | 3 | 2 | 30 | Precondition check on input text |
| 3 | Duplicate card drawn in single hand | Reduced lens diversity | 4 | 3 | 2 | 24 | Draw-without-replacement semantics |
| 4 | Spec treated as prose when JSON expected | Parse failure in MCP | 5 | 3 | 2 | 30 | Strict JSON-RPC 2.0 input boundary |
| 5 | Over-reliance on cards without human judgment | Superficial pre-mortem | 6 | 3 | 3 | 54 | Documented as structured prompt aid, not oracle |
| 6 | Non-UTF-8 input file | Decode crash | 4 | 3 | 2 | 24 | Clean UTF-8 error handling |
| 7 | Mutation regression in deck selection | Silent duplicate/skip bug | 6 | 2 | 2 | 24 | `mutmut` targeting `src/shadowcards` |

## Security & Operational Boundaries

- **Air-Gapped Ready:** Zero external LLM APIs, cloud services, or telemetry.
- **No Spec Retention:** Stateless execution leaving zero background artifacts.
- **Non-Goals:** `shadowcards` is not a formal SMT/model checker or an automated security penetration-testing suite.

## Interactive Showcase & Packaging
- Live browser lab showcase: `https://skupriienko.github.io/#ai-lab`
- Console scripts: `shadowcards` and `shadowcards-mcp`.
- Build backend: `setuptools>=75.0.0`, Apache-2.0 + `NOTICE` + `LICENSE-COMMERCIAL.md`.

## Four-Deck Stress-Test Summary
- **Shadow Twin:** Targets hidden assumptions and unstated prerequisites.
- **Dialectical:** Collides competing objectives to force explicit trade-offs.
- **Fluctuation:** Injects seeded lateral disruption to break cognitive fixation.
- **Perspective Mirror:** Inverts viewpoint (adversary, maintainer, newcomer, regulator).
- **Deterministic Seeds:** Enables exact replay in RFC/PR audit threads.
- **Zero Egress:** Safe for proprietary specs and unpublished designs.

## Determinism & Packaging Notes
- Identical input text + integer seed produce identical card draws across runs.
- Built with `setuptools>=75.0.0`, Apache-2.0 licensed (`NOTICE` + `LICENSE-COMMERCIAL.md`).
- Zero external runtime dependencies (`dependencies = []`).
- Full `mypy --strict` coverage via `src/shadowcards/py.typed`.

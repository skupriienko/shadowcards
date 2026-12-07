---
name: bwi-shadow-dialectic-cards
description: BWI Card Decks engine for Shadow Twin assumption challenging, Dialectical Deck card-collision synthesis, Fluctuation stochastic perturbation, and Perspective Mirror role inversion.
---

# bwi-shadow-dialectic-cards

Use this skill to stress-test plans, architectures, and decisions using four deterministic BWI card-deck engines.

## Capabilities

1. **Shadow Twin (`shadow-twin`)**: Adversarial Jungian shadow-assumption challenger exposing blind spots and suppressed failure modes.
2. **Dialectical Deck (`dialectic`)**: Structured card-collision synthesis between thesis and antithesis cards.
3. **Fluctuation (`fluctuation`)**: Seeded stochastic perturbation draw (temperature-controlled lateral disruption).
4. **Perspective Mirror (`perspective`)**: Stakeholder role-inversion deck (#13) across opposing incentives.

## CLI Usage

```bash
bwi-shadow-dialectic-cards shadow-twin --thesis "Ship monolith first"
bwi-shadow-dialectic-cards dialectic --thesis "Zero-trust auth" --antithesis "Frictionless onboarding"
bwi-shadow-dialectic-cards fluctuation --prompt "Reduce latency" --seed 42 --count 3
bwi-shadow-dialectic-cards perspective --proposal "Deprecate v1 API" --roles "customer,oncall,security"
bwi-shadow-dialectic-cards session --thesis "Migrate DB" --seed 7
```

## MCP Server

Run `bwi-shadow-dialectic-cards-mcp` over stdio (JSON-RPC 2.0, MCP `2026-07-28`, 4 MiB guard).
Exposed tools: `sdc_shadow_twin`, `sdc_dialectic_collision`, `sdc_fluctuation_draw`, `sdc_perspective_mirror`, `sdc_full_session`, `sdc_verify_license`.

---
name: shadowcards
description: Synthesis Card Decks engine for Shadow Twin assumption challenging, Dialectical Deck card-collision synthesis, Fluctuation stochastic perturbation, and Perspective Mirror role inversion.
---

# shadowcards

Use this skill to stress-test plans, architectures, and decisions using four deterministic Synthesis Card Decks engines.

## Capabilities

1. **Shadow Twin (`shadow-twin`)**: Adversarial Jungian shadow-assumption challenger exposing blind spots and suppressed failure modes.
2. **Dialectical Deck (`dialectic`)**: Structured card-collision synthesis between thesis and antithesis cards.
3. **Fluctuation (`fluctuation`)**: Seeded stochastic perturbation draw (temperature-controlled lateral disruption).
4. **Perspective Mirror (`perspective`)**: Stakeholder role-inversion deck (#13) across opposing incentives.

## CLI Usage

```bash
shadowcards shadow-twin --thesis "Ship monolith first"
shadowcards dialectic --thesis "Zero-trust auth" --antithesis "Frictionless onboarding"
shadowcards fluctuation --prompt "Reduce latency" --seed 42 --count 3
shadowcards perspective --proposal "Deprecate v1 API" --roles "customer,oncall,security"
shadowcards session --thesis "Migrate DB" --seed 7
```

## MCP Server

Run `shadowcards-mcp` over stdio (JSON-RPC 2.0, MCP `2026-07-28`, 4 MiB guard).
Exposed tools: `sdc_shadow_twin`, `sdc_dialectic_collision`, `sdc_fluctuation_draw`, `sdc_perspective_mirror`, `sdc_full_session`, `sdc_verify_license`.

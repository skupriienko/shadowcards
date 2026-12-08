# shadowcards Technical Specification

**Package:** `shadowcards` (`shadowcards`) · **Version:** `1.0.1`

## Problem Statement

Teams ship brittle plans because proposals are rarely challenged from adversarial, stochastic, and multi-stakeholder angles.

## Architecture & Modules

- `engine.py` — `run_shadow_twin`, `run_dialectical_collision`, `draw_fluctuations`, `run_perspective_mirror`, `run_full_card_session`.
- `license_guard.py` — Offline token issuance and verification (`issue_offline_token`, `verify_license_token`).

## Invariants & Verification

- Fluctuation draws are reproducible for a given `seed`.
- Full card sessions combine all four decks deterministically.

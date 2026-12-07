"""Mutation sensitivity tests for bwi-shadow-dialectic-cards."""
from __future__ import annotations

import pytest

from bwi_shadow_dialectic_cards.engine import draw_fluctuations, run_shadow_twin
from bwi_shadow_dialectic_cards.license_guard import verify_license_token


def test_mutation_seed_changes_draw_order() -> None:
    r1 = draw_fluctuations("Scale queue", seed=1, count=5)
    r2 = draw_fluctuations("Scale queue", seed=2, count=5)
    assert [c["card_id"] for c in r1["cards"]] != [c["card_id"] for c in r2["cards"]]


def test_mutation_boundary_counts_raise() -> None:
    with pytest.raises(ValueError):
        run_shadow_twin("Valid", count=0)
    with pytest.raises(ValueError):
        draw_fluctuations("Valid", count=9)
    with pytest.raises(ValueError):
        draw_fluctuations("Valid", temperature=2.5)


def test_mutation_license_enforcement(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BWI_CARDS_ENFORCE_LICENSE", "1")
    monkeypatch.delenv("BWI_CARDS_LICENSE_TOKEN", raising=False)
    res = verify_license_token(None)
    assert res["valid"] is False
    assert res["tier"] == "unlicensed"

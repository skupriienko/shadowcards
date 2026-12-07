"""Unit tests for bwi-shadow-dialectic-cards engines and license guard."""
from __future__ import annotations

import pytest

from bwi_shadow_dialectic_cards.engine import (
    draw_fluctuations,
    run_dialectical_collision,
    run_perspective_mirror,
    run_shadow_twin,
)
from bwi_shadow_dialectic_cards.license_guard import issue_offline_token, verify_license_token


def test_shadow_twin_generates_challenges() -> None:
    res = run_shadow_twin("Adopt microservices", count=3)
    assert res["challenge_count"] == 3
    assert res["challenges"][0]["severity"] == "HIGH"
    assert "Adopt microservices" in res["challenges"][0]["inversion_prompt"]


def test_dialectical_collision_shared_and_orthogonal() -> None:
    shared = run_dialectical_collision("Fast zero-trust deployment", "Safe zero-trust rollback")
    assert shared["tension_axis"].startswith("shared_ground:")
    ortho = run_dialectical_collision("Move fast", "Zero defects")
    assert ortho["tension_axis"] == "orthogonal_tradeoff"


def test_fluctuation_deterministic_for_same_seed() -> None:
    a = draw_fluctuations("Reduce API latency", seed=99, count=4)
    b = draw_fluctuations("Reduce API latency", seed=99, count=4)
    assert a == b
    assert len(a["cards"]) == 4


def test_perspective_mirror_known_and_custom_roles() -> None:
    res = run_perspective_mirror("Drop v1 endpoint", roles=["customer", "security", "partner"])
    assert res["role_count"] == 3
    roles = [lens["role"] for lens in res["lenses"]]
    assert roles == ["customer", "security", "partner"]


def test_license_guard_tokens(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("BWI_CARDS_ENFORCE_LICENSE", raising=False)
    monkeypatch.delenv("BWI_CARDS_LICENSE_TOKEN", raising=False)
    assert verify_license_token(None)["tier"] == "community_seed"

    tok = issue_offline_token("acme", "pro", secret="sec")
    assert verify_license_token(tok, secret="sec")["valid"] is True
    assert verify_license_token("sdc_live_1234567890abcdef")["tier"] == "pro_live"

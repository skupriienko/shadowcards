"""Property-based tests for shadowcards."""

from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from shadowcards.engine import (
    draw_fluctuations,
    run_perspective_mirror,
    run_shadow_twin,
)


@settings(max_examples=15, deadline=None)
@given(count=st.integers(min_value=1, max_value=5))
def test_property_shadow_twin_count_and_uniqueness(count: int) -> None:
    res = run_shadow_twin("Launch self-serve tier", count=count)
    archetypes = [c["archetype"] for c in res["challenges"]]
    assert len(archetypes) == count
    assert len(set(archetypes)) == count


@settings(max_examples=15, deadline=None)
@given(seed=st.integers(min_value=0, max_value=10000), count=st.integers(min_value=1, max_value=8))
def test_property_fluctuation_unique_cards(seed: int, count: int) -> None:
    res = draw_fluctuations("Optimize build pipeline", seed=seed, count=count)
    ids = [c["card_id"] for c in res["cards"]]
    assert len(ids) == count
    assert len(set(ids)) == count


@settings(max_examples=15, deadline=None)
@given(
    roles=st.lists(
        st.text(alphabet="abcdefghijklmnopqrstuvwxyz", min_size=2, max_size=10),
        min_size=1,
        max_size=6,
    )
)
def test_property_perspective_mirror_preserves_role_count(roles: list[str]) -> None:
    res = run_perspective_mirror("Refactor core", roles=roles)
    assert res["role_count"] == len(roles)

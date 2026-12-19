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

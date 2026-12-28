"""Zero-dependency CLI for shadowcards."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from .engine import (
    draw_fluctuations,
    run_dialectical_collision,
    run_full_card_session,
    run_perspective_mirror,
    run_shadow_twin,
)
from .license_guard import verify_license_token


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="shadowcards",
        description="Synthesis Card Decks: Shadow Twin, Dialectical Deck, Fluctuation, and Perspective Mirror.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_shadow = sub.add_parser(
        "shadow-twin", help="Run adversarial Jungian shadow-assumption challenger."
    )
    p_shadow.add_argument("--thesis", required=True, help="Core thesis or plan to challenge.")
    p_shadow.add_argument("--count", type=int, default=3, help="Number of shadow cards (1-5).")

    p_dial = sub.add_parser("dialectic", help="Synthesize thesis and antithesis cards.")
    p_dial.add_argument("--thesis", required=True, help="Primary thesis.")
    p_dial.add_argument("--antithesis", required=True, help="Opposing antithesis.")

    p_fluc = sub.add_parser("fluctuation", help="Draw seeded stochastic perturbation cards.")
    p_fluc.add_argument("--prompt", required=True, help="Target problem or design prompt.")
    p_fluc.add_argument("--seed", type=int, default=42, help="Deterministic RNG seed.")
    p_fluc.add_argument("--count", type=int, default=3, help="Number of cards to draw.")
    p_fluc.add_argument(
        "--temperature", type=float, default=0.7, help="Perturbation temperature (0.0-2.0)."
    )

    p_persp = sub.add_parser(
        "perspective", help="Run #13 Perspective Mirror stakeholder role-inversion."
    )
    p_persp.add_argument("--proposal", required=True, help="Proposal to inspect.")
    p_persp.add_argument(
        "--roles", default="customer,oncall,security,maintainer", help="Comma-separated roles."
    )

    p_sess = sub.add_parser("session", help="Run full 4-deck card session.")
    p_sess.add_argument("--thesis", required=True, help="Core thesis or proposal.")
    p_sess.add_argument("--antithesis", default=None, help="Optional antithesis.")
    p_sess.add_argument("--seed", type=int, default=42, help="Deterministic RNG seed.")
    p_sess.add_argument("--roles", default=None, help="Optional comma-separated roles.")

    p_lic = sub.add_parser(
        "verify-license", help="Verify Community Seed or commercial license token."
    )
    p_lic.add_argument("--token", default=None, help="Commercial license token.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    payload: dict[str, Any]
    exit_code = 0

    if args.command == "shadow-twin":
        payload = run_shadow_twin(args.thesis, count=int(args.count))
    elif args.command == "dialectic":
        payload = run_dialectical_collision(args.thesis, args.antithesis)
    elif args.command == "fluctuation":
        payload = draw_fluctuations(
            args.prompt,
            seed=int(args.seed),
            count=int(args.count),
            temperature=float(args.temperature),
        )
    elif args.command == "perspective":
        roles = [r.strip() for r in str(args.roles).split(",") if r.strip()]
        payload = run_perspective_mirror(args.proposal, roles=roles)
    elif args.command == "session":
        session_roles: list[str] | None = (
            [r.strip() for r in str(args.roles).split(",") if r.strip()] if args.roles else None
        )
        payload = run_full_card_session(
            args.thesis,
            antithesis=args.antithesis,
            seed=int(args.seed),
            roles=session_roles,
        )
    elif args.command == "verify-license":
        payload = verify_license_token(args.token)
        exit_code = 0 if payload["valid"] else 1
    else:  # pragma: no cover
        parser.error(f"Unknown command: {args.command}")
        return 2

    sys.stdout.write(json.dumps(payload, indent=2) + "\n")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())

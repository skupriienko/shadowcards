"""Core Synthesis Card Decks engines: Shadow Twin, Dialectical Deck, Fluctuation, Perspective Mirror."""

from __future__ import annotations

import hashlib
import random
from typing import Any

from .models import (
    DialecticalSynthesis,
    FluctuationCard,
    PerspectiveLens,
    ShadowChallenge,
)

SHADOW_ARCHETYPES: tuple[tuple[str, str, str, str], ...] = (
    (
        "The Unspoken Incentive",
        "Assumes actors optimize for the stated goal rather than local metrics.",
        "What if every participant secretly games the KPI attached to '{thesis}'?",
        "metric_gaming_collapse",
    ),
    (
        "The Fragile Scale Assumption",
        "Assumes current volume, latency, or team size remains bounded.",
        "What breaks first when load on '{thesis}' increases 100x overnight?",
        "non_linear_bottleneck",
    ),
    (
        "The Orphaned Dependency",
        "Assumes upstream tools, vendors, or maintainers remain available.",
        "How does '{thesis}' survive if its primary dependency vanishes tomorrow?",
        "single_point_of_failure",
    ),
    (
        "The Reversible-Door Illusion",
        "Assumes the decision can be rolled back cheaply after adoption.",
        "Which irreversible state mutations does '{thesis}' lock in after day 30?",
        "one_way_door_lockin",
    ),
    (
        "The Silent Majority Rejection",
        "Assumes silent stakeholders consent to the change.",
        "Why would the quietest 80% of users abandon '{thesis}' without filing a bug?",
        "silent_churn_spiral",
    ),
)

FLUCTUATION_OPERATORS: tuple[tuple[str, str], ...] = (
    (
        "INVERT_CONSTRAINT",
        "Treat the tightest resource limit on '{prompt}' as a hard 10x advantage.",
    ),
    (
        "REMOVE_MIDDLEMAN",
        "Delete the central coordinator from '{prompt}' and observe what still works.",
    ),
    ("TIME_COMPRESS", "Force '{prompt}' to deliver verifiable value in 10% of the planned window."),
    ("ZERO_TRUST_BOUNDARY", "Assume every input to '{prompt}' is adversarial or corrupted."),
    ("ANALOGY_BIOLOGY", "Model '{prompt}' after cellular apoptosis: self-prune unused paths."),
    ("COST_ASYMMETRY", "Shift 90% of the cost of '{prompt}' from runtime to compile/review time."),
    ("RADICAL_TRANSPARENCY", "Expose the internal state of '{prompt}' as a public audit log."),
    (
        "MINIMAL_VIABLE_DELETE",
        "What happens if you delete half of '{prompt}' instead of adding features?",
    ),
)

ROLE_INVERSION_TEMPLATES: dict[str, tuple[str, str, str]] = {
    "customer": (
        "Minimize cognitive load and switching cost; reject hidden complexity.",
        "If I am a tired first-time user seeing '{proposal}', where do I quit in 15 seconds?",
        "Opaque failure or breaking workflow without migration path",
    ),
    "oncall": (
        "Maximize observability and 3 AM recoverability; reject silent magic.",
        "When '{proposal}' pages me at 03:00, what single command proves root cause?",
        "Unbounded retry storm or missing rollback switch",
    ),
    "security": (
        "Minimize blast radius and implicit trust; assume breach.",
        "How can an unauthenticated caller abuse '{proposal}' for privilege escalation?",
        "Unbounded payload, missing authz check, or secret leakage",
    ),
    "regulator": (
        "Maximize auditability, provenance, and deterministic reproducibility.",
        "Can '{proposal}' produce a tamper-evident audit trail for a decision made 6 months ago?",
        "Unlogged mutation or non-deterministic compliance gate",
    ),
    "competitor": (
        "Exploit the slowest, highest-friction part of '{proposal}' to win users.",
        "Where does '{proposal}' over-engineer while leaving a 10x simpler wedge open?",
        "Complexity tax exceeding perceived user value",
    ),
    "maintainer": (
        "Minimize long-term surface area, dependencies, and cognitive debt.",
        "Six months from now, who understands '{proposal}' without its original author?",
        "Zero-test coupling or undocumented implicit invariants",
    ),
}


def run_shadow_twin(thesis: str, count: int = 3) -> dict[str, Any]:
    """Generate deterministic Jungian shadow-assumption challenges for ``thesis``."""
    clean = thesis.strip()
    if not clean:
        raise ValueError("thesis must not be empty")
    if count < 1 or count > len(SHADOW_ARCHETYPES):
        raise ValueError(f"count must be between 1 and {len(SHADOW_ARCHETYPES)}")

    digest = hashlib.sha256(clean.encode("utf-8")).digest()
    start_idx = digest[0] % len(SHADOW_ARCHETYPES)
    challenges: list[ShadowChallenge] = []
    for offset in range(count):
        arch, assumption, prompt_tpl, mode = SHADOW_ARCHETYPES[
            (start_idx + offset) % len(SHADOW_ARCHETYPES)
        ]
        severity = "HIGH" if offset == 0 else ("MEDIUM" if offset == 1 else "LOW")
        challenges.append(
            ShadowChallenge(
                archetype=arch,
                hidden_assumption=assumption,
                inversion_prompt=prompt_tpl.format(thesis=clean),
                failure_mode=mode,
                severity=severity,
            )
        )
    return {
        "thesis": clean,
        "challenge_count": len(challenges),
        "challenges": [c.to_dict() for c in challenges],
    }


def run_dialectical_collision(thesis: str, antithesis: str) -> dict[str, Any]:
    """Synthesize a thesis card and antithesis card into a falsifiable synthesis vector."""
    clean_t = thesis.strip()
    clean_a = antithesis.strip()
    if not clean_t or not clean_a:
        raise ValueError("Both thesis and antithesis must be non-empty")

    t_words = {w.lower() for w in clean_t.split() if len(w) > 3}
    a_words = {w.lower() for w in clean_a.split() if len(w) > 3}
    shared = sorted(t_words & a_words)
    axis = f"shared_ground:{','.join(shared[:3])}" if shared else "orthogonal_tradeoff"

    synthesis = DialecticalSynthesis(
        thesis=clean_t,
        antithesis=clean_a,
        tension_axis=axis,
        synthesis_vector=(
            f"Preserve '{clean_t}' as the default invariant while enforcing "
            f"'{clean_a}' as a bounded guardrail at explicit boundaries."
        ),
        falsification_test=(
            f"Verify under load that '{clean_t}' does not violate '{clean_a}' "
            f"across 3 adversarial boundary cases."
        ),
    )
    return synthesis.to_dict()


def draw_fluctuations(
    prompt: str,
    seed: int = 42,
    count: int = 3,
    temperature: float = 0.7,
) -> dict[str, Any]:
    """Draw ``count`` seeded stochastic perturbation cards."""
    clean = prompt.strip()
    if not clean:
        raise ValueError("prompt must not be empty")
    if count < 1 or count > len(FLUCTUATION_OPERATORS):
        raise ValueError(f"count must be between 1 and {len(FLUCTUATION_OPERATORS)}")
    if not (0.0 <= temperature <= 2.0):
        raise ValueError("temperature must be between 0.0 and 2.0")

    rng = random.Random(seed)
    indices = list(range(len(FLUCTUATION_OPERATORS)))
    rng.shuffle(indices)
    chosen = indices[:count]

    cards = [
        FluctuationCard(
            card_id=f"FLUC-{idx + 1:02d}",
            operator=FLUCTUATION_OPERATORS[idx][0],
            temperature=round(temperature, 3),
            perturbation_prompt=FLUCTUATION_OPERATORS[idx][1].format(prompt=clean),
        )
        for idx in chosen
    ]
    return {
        "prompt": clean,
        "seed": seed,
        "temperature": round(temperature, 3),
        "cards": [c.to_dict() for c in cards],
    }


def run_perspective_mirror(proposal: str, roles: list[str] | None = None) -> dict[str, Any]:
    """Evaluate ``proposal`` through inverted stakeholder incentive lenses (#13)."""
    clean = proposal.strip()
    if not clean:
        raise ValueError("proposal must not be empty")

    target_roles = (
        [r.strip().lower() for r in roles if r.strip()]
        if roles
        else [
            "customer",
            "oncall",
            "security",
            "maintainer",
        ]
    )
    lenses: list[PerspectiveLens] = []
    for role in target_roles:
        if role in ROLE_INVERSION_TEMPLATES:
            incentive, q_tpl, veto = ROLE_INVERSION_TEMPLATES[role]
            lenses.append(
                PerspectiveLens(
                    role=role,
                    inverted_incentive=incentive,
                    blind_spot_question=q_tpl.format(proposal=clean),
                    veto_condition=veto,
                )
            )
        else:
            lenses.append(
                PerspectiveLens(
                    role=role,
                    inverted_incentive=f"Protect '{role}' autonomy and reject uncompensated risk.",
                    blind_spot_question=f"How does '{clean}' impose hidden cost on {role}?",
                    veto_condition=f"Unmitigated externality impacting {role}",
                )
            )
    return {
        "proposal": clean,
        "role_count": len(lenses),
        "lenses": [lens.to_dict() for lens in lenses],
    }


def run_full_card_session(
    thesis: str,
    antithesis: str | None = None,
    seed: int = 42,
    roles: list[str] | None = None,
) -> dict[str, Any]:
    """Run all four Synthesis Card Decks in a single structured session."""
    shadow = run_shadow_twin(thesis, count=3)
    anti = (
        antithesis.strip()
        if antithesis and antithesis.strip()
        else shadow["challenges"][0]["inversion_prompt"]
    )
    dialectic = run_dialectical_collision(thesis, anti)
    fluctuations = draw_fluctuations(thesis, seed=seed, count=3)
    mirror = run_perspective_mirror(thesis, roles=roles)
    return {
        "thesis": thesis.strip(),
        "shadow_twin": shadow,
        "dialectical_deck": dialectic,
        "fluctuation": fluctuations,
        "perspective_mirror": mirror,
    }

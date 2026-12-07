"""Immutable data models for bwi-shadow-dialectic-cards."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ShadowChallenge:
    """Adversarial Jungian shadow-assumption challenge."""

    archetype: str
    hidden_assumption: str
    inversion_prompt: str
    failure_mode: str
    severity: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class DialecticalSynthesis:
    """Structured card-collision synthesis between thesis and antithesis."""

    thesis: str
    antithesis: str
    tension_axis: str
    synthesis_vector: str
    falsification_test: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class FluctuationCard:
    """Stochastic perturbation draw card."""

    card_id: str
    operator: str
    temperature: float
    perturbation_prompt: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class PerspectiveLens:
    """Stakeholder role-inversion lens (#13 Perspective Mirror)."""

    role: str
    inverted_incentive: str
    blind_spot_question: str
    veto_condition: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

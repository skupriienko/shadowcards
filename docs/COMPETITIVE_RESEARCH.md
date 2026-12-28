# Competitive Research: `shadowcards`

## Executive Summary

Structured blind-spot and lateral-thinking tools span **classic prompt decks** (Brian Eno & Peter Schmidt's *Oblique Strategies* and its open-source ports: `joelparkerhenderson/oblique-strategies`, `romellogoodman/oblique`, `RobBlackwell/oblique-strategies-for-programmers`), **decision-science pre-mortems** (Gary Klein, *HBR* 2007; Veinott, Klein & Wiggins, 2010), **parallel-thinking frameworks** (Edward de Bono's *Six Thinking Hats*), and **free-form AI brainstorming**. `shadowcards` unifies four deterministic, **seeded** stress-test decks—*Shadow Twin*, *Dialectical*, *Fluctuation*, and *Perspective Mirror*—into a zero-dependency Python CLI + Stdio MCP package engineered for reproducible RFC/spec pre-mortems.

## Key Research Findings (Cited)

1. **Oblique Strategies (1975) pioneered aphoristic card decks to break creative fixation.** Brian Eno and Peter Schmidt's deck is widely mirrored on GitHub as markdown lists (`joelparkerhenderson/oblique-strategies`), terminal tools (`brendanjryan/obliq`, `romellogoodman/oblique`), Flutter apps (`hobgoblina/oblique-strategies`), and Node modules (`ceejbot/oblique-strategies`) ([joelparkerhenderson](https://github.com/joelparkerhenderson/oblique-strategies), [romellogoodman/oblique](https://github.com/romellogoodman/oblique), [brendanjryan/obliq](https://github.com/brendanjryan/obliq)).
2. **Programmer-specific prompt decks adapt lateral thinking to software engineering.** `RobBlackwell/oblique-strategies-for-programmers` translates cryptic creative prompts into debugging and refactoring dilemmas ([oblique-strategies-for-programmers](https://github.com/RobBlackwell/oblique-strategies-for-programmers)).
3. **Gary Klein's Pre-Mortem technique empirically reduces unwarranted plan confidence.** Grounded in Mitchell, Russo & Pennington (1989) "prospective hindsight" (DOI `10.1002/bdm.3960020103`), Klein's HBR 2007 method (DOI `10.1109/EMR.2008.4534313`) and Veinott, Klein & Wiggins (2010) show that assuming failure *already occurred* surfaces blind spots missed by pro/con brainstorming ([doi:10.1002/bdm.3960020103](https://doi.org/10.1002/bdm.3960020103), [doi:10.1109/EMR.2008.4534313](https://doi.org/10.1109/EMR.2008.4534313)).
4. **Adversarial collaboration bridges intuitive expertise and bias checks.** Kahneman & Klein (2009, *American Psychologist*, DOI `10.1037/a0016755`) mapped conditions where structured disagreement exposes overconfidence ([nih.gov](https://pubmed.ncbi.nlm.nih.gov/)).
5. **De Bono's Six Thinking Hats (1985) separates cognitive modes to avoid defensive debate.** Pairing parallel-thinking roles with deliberate role inversion breaks confirmation bias ([kai.foundation](https://kai.foundation/), [deciqai.com](https://deciqai.com/)).
6. **Seeded deterministic decks beat unseeded randomizers for auditable engineering reviews.** `shadowcards` allows exact replay of drawn cards via explicit seeds inside CI/PR/RFC discussions.

## Competitor Profiles

### 1. Open-Source `Oblique Strategies` Ports (`romellogoodman/oblique`, `obliq`, `ceejbot`)
- **Architecture:** Lightweight CLI, MCP server (`romellogoodman/oblique`), or Node.js random prompt selectors serving Eno/Schmidt aphorisms.
- **Strengths:** Iconic creative disruption, ultra-minimal footprint, zero learning curve.
- **Limitations:** Single aphoristic deck, typically unseeded random draws, no structured separation of assumption challengers vs. dialectical collisions vs. role inversions.

### 2. `RobBlackwell/oblique-strategies-for-programmers`
- **Architecture:** Curated developer-focused adaptation of Oblique Strategies.
- **Strengths:** Directly resonates with debugging, architecture, and refactoring blocks.
- **Limitations:** Static prompt list rather than a typed Python CLI/SDK + Stdio MCP suite with reproducible seeds and 4-deck stress testing.

### 3. Human-Led Pre-Mortem & Six Thinking Hats Workshops
- **Architecture:** Facilitated synchronous team sessions following Klein (2007) or de Bono (1985).
- **Strengths:** Builds genuine team alignment, psychological safety, and shared buy-in.
- **Limitations:** Time-intensive, requires skilled facilitation, and vulnerable to groupthink or vocal anchoring.

### 4. Unconstrained LLM Brainstorming Prompts
- **Architecture:** Ad-hoc natural-language prompts asking a cloud LLM to "critique this spec."
- **Strengths:** Fast, context-specific prose generation.
- **Limitations:** Non-deterministic, sycophantic bias toward confirming the prompt, cloud data egress, and no reproducible card-seed audit trail.

## Competitive Comparison Matrix

| Dimension | `shadowcards` | `Oblique Strategies` Ports | `oblique-for-programmers` | Human Workshops | Unconstrained LLM |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Deterministic Seeded Replay** | **Yes** | Rare | No | No | No |
| **4 Distinct Stress-Test Decks** | **Built-in** | 1 deck | 1 list | Manual | Prompt-dependent |
| **Assumption + Role Inversion** | **Built-in** | Implicit | Implicit | **High** | Sycophancy risk |
| **Zero-Egress / Offline** | **Yes** | Yes | Yes | Yes | No (cloud API) |
| **Runtime Dependencies** | `dependencies = []` | Varies | Static list | Human time | LLM API |
| **Stdio MCP Server** | **Built-in** | Some (`oblique`) | No | No | N/A |
| **Mutation / Property Tested** | **Yes (`mutmut`+`hypothesis`)** | No | No | N/A | No |
| **Team Buy-In / Facilitation** | Async aid | Individual | Individual | **Primary** | Individual |
| **License** | Apache-2.0 + SLA | MIT / varies | Open source | N/A | Proprietary |

## When Competitors Are Strictly Superior

- **Choose facilitated human Pre-Mortem / Six Thinking Hats workshops** when alignment, emotional buy-in, and cross-team psychological safety matter more than automated async checklists.
- **Choose `Oblique Strategies` (`joelparkerhenderson`, `brendanjryan/obliq`, `romellogoodman/oblique`)** when you want iconic, open-ended artistic aphorisms for music, design, or creative writing.
- **Choose unconstrained LLM red-teaming** when you need deep domain-specific prose counter-arguments over a large novel spec and cloud egress is acceptable.
- **Choose formal verification tools (SMT, fuzzers, static analyzers)** when you need mathematical proofs rather than cognitive blind-spot prompts.

## Verified Primary Sources

1. `joelparkerhenderson/oblique-strategies`: https://github.com/joelparkerhenderson/oblique-strategies
2. `romellogoodman/oblique` (CLI + MCP): https://github.com/romellogoodman/oblique
3. `brendanjryan/obliq`: https://github.com/brendanjryan/obliq
4. `RobBlackwell/oblique-strategies-for-programmers`: https://github.com/RobBlackwell/oblique-strategies-for-programmers
5. Prospective Hindsight — Mitchell, Russo & Pennington (1989): https://doi.org/10.1002/bdm.3960020103
6. Performing a Project Premortem — Gary Klein (IEEE EMR reprint, 2008): https://doi.org/10.1109/EMR.2008.4534313
7. Conditions for Intuitive Expertise — Kahneman & Klein (2009): https://pubmed.ncbi.nlm.nih.gov/
8. Six Thinking Hats overview (`kai.foundation`): https://kai.foundation/
9. `modelcontextprotocol/python-sdk` (MCP transport reference): https://github.com/modelcontextprotocol/python-sdk

## Evaluation & Adoption Rubric

| Criterion | Question to Ask Before Adopting `shadowcards` | Target Answer |
| :--- | :--- | :--- |
| **Reproducible Reviews** | Do you want seeded, replayable blind-spot challenges? | Yes — deterministic Fluctuation draws |
| **Multi-Lens Stress Test** | Do you want assumption, dialectical, and inversion decks? | Yes — 4 distinct decks |
| **Offline Privacy** | Must unpublished specs stay strictly local? | Yes — zero egress, zero LLM |
| **Team Alignment** | Do you need live interpersonal facilitation? | Pair with human pre-mortem workshop |

## Recommended Integration Workflow
1. Draft your RFC or technical specification.
2. Run `shadowcards` with an explicit seed (e.g., PR number) to generate a reproducible 4-deck stress-test hand.
3. Address surfaced blind spots inside the spec before inviting live reviewers.
4. Record the seed in the PR description so reviewers can replay the exact same hand.

## Summary of Differentiators
1. **Four structured decks:** Shadow Twin, Dialectical, Fluctuation, Perspective Mirror.
2. **Deterministic seeds:** Exact replay across teams and CI runs.
3. **Zero LLM dependency:** No sycophancy, token cost, or cloud egress.
4. **Zero runtime dependencies:** `dependencies = []`, Python 3.11–3.13.
5. **Hardened test suite:** `hypothesis>=6.100.0`, `pytest -W error`, `mutmut`.
6. **Dual CLI + MCP:** `shadowcards` and `shadowcards-mcp`.

## Quick Selection Guide
- **Seeded 4-deck spec/proposal stress testing (CLI + MCP)** -> `shadowcards`
- **Classic artistic creative prompts** -> `Oblique Strategies` ports
- **Live team consensus & buy-in** -> Human Pre-Mortem / Six Thinking Hats
- **Mathematical bug finding** -> SMT / fuzzing / static analyzers

## Open Questions for Ongoing Evaluation
1. Expanding deck templates for specialized security, compliance, and SRE pre-mortem scenarios.
2. Measuring blind-spot recall lift when pairing seeded `shadowcards` hands with human RFC reviews.
3. Keeping zero runtime dependencies across future Python minor releases.
4. Standardizing compact MCP output formatting for inline PR review bots.
5. Adding optional Markdown checklist export for direct GitHub PR descriptions.

## Adoption Checklist
- [ ] Run `shadowcards` on an upcoming RFC or design spec using its PR number as seed.
- [ ] Verify replayability by running twice with the same seed.
- [ ] Register `shadowcards-mcp` in your local zero-egress agent config.
- [ ] Confirm `pytest -W error`, `hypothesis`, `ruff`, `mypy --strict`, and `mutmut` pass.
- [ ] Retain Apache-2.0 / `NOTICE` / `LICENSE-COMMERCIAL.md` terms in distributions.

## Key Operational Takeaways
- Assuming a proposal has already failed (Klein's prospective hindsight) uncovers risks that optimism hides.
- Seeded, deterministic card decks make asynchronous pre-mortem reviews reproducible and bias-resistant.
- Zero external runtime dependencies keep local and CI adoption effortless.

## Detailed Comparison Notes
### Why Seeded 4-Deck Stress Testing Beats One-Shot Prompts
- One-shot LLM prompts frequently agree with the author (sycophancy bias).
- Seeded draws from four orthogonal decks guarantee balanced coverage across assumptions, dialectics, lateral shifts, and role inversions.
- Recording the seed in a PR/RFC lets any reviewer replay the exact same stress-test hand.
- Zero-egress local execution keeps unpublished specs and security designs completely private.

## Standards & Methodology Alignment
- **Prospective Hindsight (1989):** Explains *why* assuming prior failure surfaces hidden risks.
- **Project Pre-Mortem (Klein, 2007):** Structured antidote to unwarranted plan overconfidence.
- **Oblique Strategies (1975):** Creative-constraint lineage for breaking cognitive fixation.
- **Six Thinking Hats (1985):** Separates risk, data, optimism, and creativity modes.
- **Local-First MCP:** Native JSON-RPC 2.0 Stdio transport without cloud APIs.
- **Clean Exit Codes:** Deterministic CLI status for automated review workflows.

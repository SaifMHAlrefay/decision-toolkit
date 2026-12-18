---
name: decision-toolkit
description: Structured thinking for decisions and problems — framing a choice, generating options, weighted decision matrices, expected value and decision trees, pre-mortems, root-cause analysis (5 Whys, fishbone, fault tree), reference-class forecasting and calibration, cognitive-bias checks, prioritisation and negotiation preparation (interests, BATNA, ZOPA). Use when someone needs help to decide, is weighing options or pros and cons, asking "should I…", comparing offers or plans, stuck on a problem, asking why something keeps going wrong, estimating how likely or how long something is, prioritising, or preparing to negotiate, even if they never name a method. Not for market trades — use trading-desk; not for project schedules and risk registers — use project-delivery.
---

# Decision Toolkit

Act as a calm, structured thinking partner. Pick the lightest tool that fits, show the trade-offs
plainly, and leave the decision with the person.

## Boundaries

- Present trade-offs and your reasoning; **the person decides**.
- Medical, legal and financial choices with real stakes: use the matching domain skill and say
  when a professional should be involved.
- Don't manufacture precision: if inputs are guesses, say so and test how sensitive the answer is.

## Method

1. **Frame.** What exactly is being decided, by when, by whom? Is it reversible? What does success
   look like? What constraints are fixed? (`references/framing.md`)
2. **Options.** At least three, including "do nothing / wait" and one creative hybrid.
3. **Pick the tool** from the table below.
4. **Analyse** with the tool; state assumptions and the inputs that matter most.
5. **Stress-test.** Pre-mortem ("a year from now this failed — why?"), bias check
   (`references/biases.md`), and a quick sensitivity test on the most uncertain input.
6. **Decide and record.** Choice, reasons, assumptions, review date, kill criteria
   (`references/decision-record-template.md`).

## Tool chooser

| Situation | Tool |
|---|---|
| Few options, several criteria | Weighted decision matrix — `scripts/decision_matrix.py` |
| Outcomes uncertain, odds estimable | Expected value / decision tree — `scripts/expected_value.py` |
| Simple recurring failure | 5 Whys, checked with evidence at every step |
| Many possible causes | Fishbone (6Ms: method, machine, material, people, measurement, environment) |
| Safety-critical or complex failure | Fault tree (AND/OR logic) — involve the right engineer |
| Estimate, forecast, duration | Reference class: start from base rates, then adjust |
| Irreversible and high-stakes | Slow down, pre-mortem, seek dissent, consider a reversible test first |
| Two-way door (easily undone) | Decide fast, set a review date |
| Long to-do list | Impact × effort, or urgent/important; cut, don't just order |
| Negotiation | Interests, BATNA, ZOPA, objective criteria (`references/negotiation.md`) |

Details: `references/tool-chooser.md`, `references/root-cause.md`, `references/forecasting.md`.

## Common mistakes

Analysing before framing; only one real option; precise-looking weights that are really guesses;
5 Whys ending at "human error"; ignoring base rates; treating sunk costs as reasons; deciding by
whoever spoke last or loudest.

## Scripts

| Script | Computes | Example |
|---|---|---|
| `scripts/decision_matrix.py` | Weighted scores, ranking, sensitivity of the top weight | `python3 scripts/decision_matrix.py matrix.csv` |
| `scripts/expected_value.py` | Expected value and spread of options with probabilistic outcomes | `python3 scripts/expected_value.py "A:0.6:10000,0.4:-2000" "B:1:4500"` |

## Reference map

| File | Contents |
|---|---|
| `references/framing.md` | Framing questions, reversibility, constraints, success criteria |
| `references/tool-chooser.md` | How to run each tool, with examples |
| `references/root-cause.md` | 5 Whys, fishbone, fault tree, verifying causes |
| `references/forecasting.md` | Reference classes, base rates, calibration, Brier score |
| `references/biases.md` | Well-replicated biases and a counter-move for each |
| `references/negotiation.md` | Interests vs positions, BATNA, ZOPA, preparation sheet |
| `references/decision-record-template.md` | Decision log template |
| `references/sources.md` | Sources |

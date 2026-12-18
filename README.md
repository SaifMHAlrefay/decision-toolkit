# Decision Toolkit

**Frame decisions, compare options, find root causes, forecast honestly and prepare negotiations — the lightest tool that fits.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Thinking). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

## What's inside

```
decision-toolkit/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/biases.md` | Biases worth checking (well replicated) |
| `references/decision-record-template.md` | Decision record |
| `references/forecasting.md` | Forecasting and estimates |
| `references/framing.md` | Framing a decision |
| `references/negotiation.md` | Negotiation preparation |
| `references/root-cause.md` | Root-cause analysis |
| `references/sources.md` | Sources |
| `references/tool-chooser.md` | Running the tools |

| Script | What it does |
|---|---|
| `scripts/decision_matrix.py` | Weighted decision matrix with ranking and a sensitivity test on the heaviest weight. |
| `scripts/expected_value.py` | Expected value, best and worst case for options with probabilistic outcomes. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/decision-toolkit ~/.claude/skills/decision-toolkit
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/decision-toolkit .claude/skills/decision-toolkit
```

**Claude.ai / Claude desktop app**: download [`dist/decision-toolkit.skill`](dist/decision-toolkit.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Help me decide between these three job offers.

> Why does this keep failing? Walk me through a root-cause analysis.

> Build a weighted decision matrix for choosing a supplier.

> Run a pre-mortem on my launch plan.

> Prepare me to negotiate a better price.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay

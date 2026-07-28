# Moments Psych Observer maintenance notes

## Product contract

This is a non-diagnostic reflection skill for authorized social-post material. Every observation needs supplied evidence, possibility language, an alternative explanation, and an explicit confidence level. The outcome is self-understanding or safer communication, not a judgment about another person.

## Source of truth

- Main workflow: `moments-psych-observer/SKILL.md`
- Evidence and safety boundary: `moments-psych-observer/references/evidence-and-safety.md`
- Route-specific templates: `moments-psych-observer/references/self-analysis.md` and `other-analysis.md`
- Packaging: `scripts/package_skill.py`
- Distribution check: `tests/test_package.py`

## Verify before release

```bash
python scripts/package_skill.py
python tests/test_package.py
```

Confirm that `dist/moments-psych-observer.skill` contains every current file from `moments-psych-observer/`, including `agents/openai.yaml` and the evidence-and-safety reference.

## Hard boundaries

- Never commit real social posts, screenshots, names, identifiers, private messages, or user analyses.
- Do not add clinical labels, risk predictions, protected-trait inference, surveillance advice, or manipulation tactics.
- Stop the workflow and direct the user to real-world help for imminent harm, violence, abuse, or emergency signals.

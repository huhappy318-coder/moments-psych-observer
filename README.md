# Moments Psych Observer

Moments Psych Observer is a cautious, evidence-bounded reflection skill for a user's own social posts or social material they are authorized to share. It helps turn scattered posts into tentative observations and respectful next steps.

It is not mind reading, diagnosis, prediction, surveillance, or a tool for judging someone who is not present.

## What the skill does

- Routes self-reflection and third-party reflection differently.
- Grounds each observation in supplied material, an alternative explanation, and a confidence level.
- Keeps social posts in context: they are curated public-facing content, not a complete person.
- Produces self-care-oriented guidance for self-analysis and consent-respecting communication ideas for third-party material.

## Safety boundary

Only provide material you may share. The skill will not profile minors, infer protected traits or clinical conditions, help manipulate someone, or assess emergencies from posts. For immediate danger, contact local emergency services, a crisis service, or a trusted person instead of requesting a profile.

## Install

Copy the [`moments-psych-observer/`](moments-psych-observer/) folder into a compatible skills directory. The included [`dist/moments-psych-observer.skill`](dist/moments-psych-observer.skill) is the same package in archive form.

## Verify and package

Python 3.10+ is sufficient.

```bash
python tests/test_package.py
python scripts/package_skill.py
python tests/test_package.py
```

The second command refreshes the committed distribution archive. Run the final test after any change under `moments-psych-observer/`.

## Repository layout

- `moments-psych-observer/SKILL.md` — workflow and non-diagnostic rules.
- `moments-psych-observer/references/` — theory, route templates, evidence, and safety boundary.
- `scripts/package_skill.py` — deterministic `.skill` builder.
- `tests/test_package.py` — checks the distribution archive matches source.
- `REMIND.md` — release and data-handling checklist.

## License

MIT. See [LICENSE](LICENSE).

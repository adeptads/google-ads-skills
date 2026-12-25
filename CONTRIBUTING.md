# Contributing a workflow

1. Identify one decision missing from the [catalog](CATALOG.md). Improve an existing skill if the buyer question is already covered.
2. Use the [skill standard](SKILL-STANDARD.md). Put the skill under `skills/<name>/SKILL.md` with matching name and description. Keep examples fictional. Never commit client exports, credentials, contact lists or private links.
3. Add the short name to the appropriate pack in `scripts/package.py`. Keep every skill self-contained when copied alone. Use the Python standard library for scripts and add a positive and negative test.
4. Regenerate and check the distribution. Review archive contents before sharing.

```sh
python3 scripts/package.py
python3 scripts/package.py --check
python3 -B -m unittest discover -s tests
```

If you use Claude Code, run `claude plugin validate .`. To check discovery, run `npx skills add . --list`. Include the prompt, sample output and a case where the skill should withhold a recommendation in your pull request.

# Contributing a workflow

1. Identify one decision missing from the [catalog](CATALOG.md). Improve an existing skill if the buyer question is already covered.
2. Use the [skill standard](SKILL-STANDARD.md). Put the skill under `skills/<name>/SKILL.md` with matching name and description. Keep examples fictional. Never commit client exports, credentials, contact lists or private links.
3. Add the short name to the appropriate pack in `scripts/package.py`. Keep every skill self-contained when copied alone. Use the Python standard library for scripts, keep them working on Python 3.9 and add a positive and negative test.
4. Rebuild, then run the checks.

```sh
python3 scripts/package.py
python3 scripts/package.py --check
python3 -B -m unittest discover -s tests
```

The first command updates `CATALOG.md` and writes the ZIP files to `dist/`. Commit `CATALOG.md`. Git ignores `dist/`, and a test fails if a ZIP or PDF appears anywhere else. The same checks run on every push and pull request.

If you use Claude Code, run `claude plugin validate .`. To check discovery, run `npx skills add . --list`. Include the prompt, sample output and a case where the skill should withhold a recommendation in your pull request.

## Release a version

1. Set the same `version` in `plugin.json` and `.claude-plugin/plugin.json`.
2. Add a `## <version> - <date>` section to `CHANGELOG.md`. Its text becomes the release notes.
3. Run `python3 scripts/package.py --release v<version>`. It checks the tag against the manifests and writes the ZIP files and notes to `dist/`.
4. Merge to `main`, wait for CI to pass, then push the tag `v<version>` on that commit. The release workflow builds the ZIP files again and attaches them to a GitHub Release.

The download links in the README and catalog point to the latest release, so they work only after the workflow finishes.

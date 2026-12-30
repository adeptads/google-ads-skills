# Changelog

## 1.1.1 - 2026-12-30

### Changed

- Clarified how free skills help you draft campaigns and plan expansions, and how the connected AdeptAds plugin implements that work in Google Ads.

### Removed

- `marketing-meta-ads-audit`. It did not fit a Google Ads library, so the library now has 59 skills.

## 1.1.0 - 2026-12-25

### Changed

- The plugin is now called `adeptads-marketing-skills`. It was `google-ads-skills`. Skill names and the repository name stay the same. If you installed the old one in Claude Code, run `claude plugin marketplace update adeptads-marketing`, then `claude plugin install adeptads-marketing-skills@adeptads-marketing`.
- ZIP files are attached to each GitHub Release and are no longer stored in the repository. Existing links to `downloads/` stop working.
- `all-skills.zip` and the six pack ZIPs are now complete plugins, so each one uploads to Claude as a single file. Create, expand and the full library include the four specialist agents.
- Skill descriptions are about a third shorter, so more of them fit in Claude's skill list. References to other skills now use names that exist.
- Rules that rely on a number now link a source, show a formula or ask for your own figure.
- The bike shop example shows its review page as an image instead of a PDF.

### Added

- The connected plugin `adeptads-google-ads` can be installed from the same marketplace. It is optional and needs an AdeptAds account. The free skills still include no server and ask for no login.
- The search terms script prints a readable table and lists converting searches that are not keywords yet.
- `individual-skills.zip` has a README on which skill to pick and how to upload it.
- Tests run on every push and pull request.
- An issue form for reporting a wrong or unsafe answer.

## 1.0.0 - 2026-12-25

- 60 skills for creating, expanding and auditing Google Ads campaigns, SEO, creative work and other ad channels.
- Four specialist agents for offer research, strategy, copywriting and review.
- Offline CSV tools with fictional examples. The search terms tool reads exports in seven languages.
- Plugin manifests for Claude Code and Codex.

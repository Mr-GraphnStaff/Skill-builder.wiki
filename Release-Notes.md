# Release notes

## Pending preview 0.13.1 — settings in the gear

This is a candidate notice, **not a delivery confirmation**. Stable stays **0.12.1** and the last confirmed public preview is **0.13.0**.

- Work-folder, preview repository URL and local repository path are configured through VS Code Extension Settings; the workbench shows a compact read-only summary and a gear instead of duplicate setup forms.
- Two preview-specific repository settings preserve existing saved associations when unset; explicit empty URL disconnects sharing, and explicit empty local path disables local reuse. Settings saving performs no network action or automatic data move.
- Explicit Palette commands handle sign-in, verification, pull, repository-skill opening and repository creation. Creating a repository does not select it automatically.
- Changed configuration requires a fresh sharing summary and is checked again before remote writes. An active draft retains its original work folder until you save and reopen the workbench.
- Candidate packaging selects the **AI** Marketplace category. A source/package choice does not establish the current public listing's metadata; readback remains pending.

See [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) for the version-specific walkthrough. Build, catalog, channel-switch and installed-state evidence will be recorded after verification.

Delivery status verified **November 1, 2026**. Stable **0.12.1** and public preview **0.13.0** are available. Check the installed version separately in VS Code.

## Public preview 0.13.0 — November 1, 2026

- Restores the intended version ordering: preview 0.13.0 is newer than stable 0.12.1.
- Includes the reviewed literal-path comparison fix for replacing a version that moves unchanged files.
- Preserves preview data isolation and existing preview diagnostics controls.
- This is a bug-fix/channel repair during the release freeze, not a new feature release.

**Delivery verified:** published package bytes matched the reviewed artifact; Marketplace reports a validated latest pre-release 0.13.0 while retaining stable 0.12.1 without the pre-release flag. Both VS Code channel-switch actions were enabled in isolated stable and preview test fixtures. Automated checks passed 328 tests, and isolated native activation smoke passed. These checks do not establish installation on any particular user's computer or human acceptance of their workflow.

Published preview artifact source: [commit c750ff6](https://github.com/Mr-GraphnStaff/Skill-builder/commit/c750ff6).

## Stable 0.12.1 — November 1, 2026

Fixes false **“Commit contents differ from the reviewed release”** rejection when unchanged files move while a selected version is replaced. Literal changed paths are compared consistently before and after the commit. Integrity, outside-path and reviewed-content protections remain.

Published artifact source: [stable hotfix commit 8c7682d](https://github.com/Mr-GraphnStaff/Skill-builder/commit/8c7682ddbeeab7a23d16f03c9c21f745e6ab3ecc). The later [delivery receipt 95c7c81](https://github.com/Mr-GraphnStaff/Skill-builder/commit/95c7c81) records delivery documentation; it is not the artifact's source commit.

## Stable 0.12.0 — November 1, 2026

Promoted the tested 0.11.13 workflow: detailed Activity and focus feedback, activity scoped to each skill workflow, structural Sanity check, local repository data reuse, and fewer repeated historical release checks.

Stable preserves explicit work-folder/settings choices without automatically migrating preview work. Local performance recording and the **SkillJetty: Show Performance Log** Command Palette command remain; the workbench log button is hidden.

## Earlier public preview 0.11.13 — October 31, 2026

Fixed Activity carrying history across unrelated skill workflows. A new skill starts fresh numbering while its own check/package/submission steps stay together. Canceled and failed opening attempts retain useful prior context.

This preview predates the moved-file comparison hotfix. After stable 0.12.1 became newer, leaving 0.11.13 in Marketplace history was insufficient for the intended channel-switch experience. Published preview 0.13.0 repairs that mistake.

For older implementation history, see the [source changelog](https://github.com/Mr-GraphnStaff/Skill-builder/blob/main/CHANGELOG.md). For current channel selection, see [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels).

## Marketplace category correction — prepared, not published

SkillJetty is an AI skill-authoring tool. The source metadata for both channels is prepared to use the **AI** category. The already published packages and current listing categories have not been changed by that preparation. The inspected Marketplace management interface offers package upload for updates, with no category-only editor. No additional package was uploaded for this correction; delivery awaits the next authorized package update.

# Release notes

Delivery status recorded **November 1, 2026**. This page distinguishes shipped stable changes from a preview still being delivered. Check the installed version separately in VS Code.

## Public preview 0.13.0 — delivery in progress

- Restores the intended version ordering: preview 0.13.0 is newer than stable 0.12.1.
- Includes the reviewed literal-path comparison fix for replacing a version that moves unchanged files.
- Preserves preview data isolation and existing preview diagnostics controls.
- This is a bug-fix/channel repair during the release freeze, not a new feature release.

**Not yet confirmed on this page:** Marketplace publication, validated channel flags and restored channel switching. Build or test success alone is not publication acceptance.

## Stable 0.12.1 — November 1, 2026

Fixes false **“Commit contents differ from the reviewed release”** rejection when unchanged files move while a selected version is replaced. Literal changed paths are compared consistently before and after the commit. Integrity, outside-path and reviewed-content protections remain.

Published artifact source: [stable hotfix commit 8c7682d](https://github.com/Mr-GraphnStaff/Skill-builder/commit/8c7682ddbeeab7a23d16f03c9c21f745e6ab3ecc). The later [delivery receipt 95c7c81](https://github.com/Mr-GraphnStaff/Skill-builder/commit/95c7c81) records delivery documentation; it is not the artifact's source commit.

## Stable 0.12.0 — November 1, 2026

Promoted the tested 0.11.13 workflow: detailed Activity and focus feedback, activity scoped to each skill workflow, structural Sanity check, local repository data reuse, and fewer repeated historical release checks.

Stable preserves explicit work-folder/settings choices without automatically migrating preview work. Local performance recording and the **SkillJetty: Show Performance Log** Command Palette command remain; the workbench log button is hidden.

## Earlier public preview 0.11.13 — October 31, 2026

Fixed Activity carrying history across unrelated skill workflows. A new skill starts fresh numbering while its own check/package/submission steps stay together. Canceled and failed opening attempts retain useful prior context.

This preview predates the moved-file comparison hotfix. After stable 0.12.1 became newer, leaving 0.11.13 in Marketplace history was insufficient for the intended channel-switch experience. Preview 0.13.0 is being delivered to repair that mistake.

For older implementation history, see the [source changelog](https://github.com/Mr-GraphnStaff/Skill-builder/blob/main/CHANGELOG.md). For current channel selection, see [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels).

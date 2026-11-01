# SkillJetty user guide

SkillJetty by DAF-TECH helps you create, edit, check, package and share portable Agent Skills in VS Code.

## Release status — November 1, 2026

- **Stable: 0.12.1.** Includes the fix for a false commit-content mismatch when replacing a version moves unchanged files.
- **Public pre-release: 0.13.0 is published and Marketplace-validated.** Both channel-switch actions were verified enabled in isolated VS Code test fixtures. The previous preview was 0.11.13.

The repair corrects Marketplace version ordering after stable 0.12.1 became newer than preview 0.11.13. This was a channel-delivery problem; it is not evidence that your skills or GitHub repository are corrupted.

## Find your next step

- [Getting Started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started): create or open a skill, check it, save a package, and submit it for review.
- [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels): choose stable or preview and understand the current channel repair.
- [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting): sign-in, missing preview controls, submission errors, and recovery.
- [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes): what changed and what is still pending.

The public extension identity is **DavidFarris.skill-builder**. Use the [official Marketplace listing](https://marketplace.visualstudio.com/items?itemName=DavidFarris.skill-builder).

Catalog and isolated-fixture verification do not establish which version is installed on any particular computer or human acceptance in your environment. Check the version and selected channel in VS Code.

This wiki records confirmed delivery separately from work in progress. See the [maintainer update procedure](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Maintainer-Update-Procedure) for how release notices are kept current. The [source changelog](https://github.com/Mr-GraphnStaff/Skill-builder/blob/main/CHANGELOG.md) preserves the implementation history.

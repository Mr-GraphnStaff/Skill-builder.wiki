# SkillJetty user guide

SkillJetty by DAF-TECH helps you create, edit, check, package and share portable Agent Skills in VS Code.

## Release status — November 1, 2026

- **Stable: 0.12.1.** Includes the fix for a false commit-content mismatch when replacing a version moves unchanged files.
- **Public pre-release: 0.13.0 is published and Marketplace-validated.** Both channel-switch actions were verified enabled in isolated VS Code test fixtures. The previous preview was 0.11.13.

The repair corrects Marketplace version ordering after stable 0.12.1 became newer than preview 0.11.13. This was a channel-delivery problem; it is not evidence that your skills or GitHub repository are corrupted.

## Find your next step

- [Start with the four Extension Settings fields](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup#open-the-same-four-field-settings-screen): **SkillJetty's gear → Extension Settings**, what to leave empty, what `skills` and `dist` mean, User versus Workspace, and where the separate Git repository is selected.
- [Concepts and Folders](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders): understand the difference between your work folder, local Git repository and GitHub destination.
- [Getting Started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started): create or open a skill, check it, save a package, and submit it for review.
- [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup): every declared setting, defaults, path examples, Verify versus Pull, and safe ignore guidance.
- [Repository Layout](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Repository-Layout): annotated folder trees and diagrams from original input through draft, release, upload and PR.
- [Optional Ctrl+Shift+P examples](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Command-Palette-Walkthrough): exact VS Code commands, settings JSON and the workbench buttons that follow.
- [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels): choose stable or preview and understand the current channel repair.
- [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting): sign-in, missing preview controls, submission errors, and recovery.
- [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes): what changed and what is still pending.

The public extension identity is **DavidFarris.skill-builder**. Use the [official Marketplace listing](https://marketplace.visualstudio.com/items?itemName=DavidFarris.skill-builder).

Catalog and isolated-fixture verification do not establish which version is installed on any particular computer or human acceptance in your environment. Check the version and selected channel in VS Code.

This wiki records confirmed delivery separately from work in progress. See the [maintainer update procedure](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Maintainer-Update-Procedure) for how release notices are kept current. The [source changelog](https://github.com/Mr-GraphnStaff/Skill-builder/blob/main/CHANGELOG.md) preserves the implementation history.

# SkillJetty user guide

<!-- project-experience -->
## Project experience — November 3, 2026

Preview **0.15.4 is being redesigned and tested; it is not yet public**. The verified public preview remains **0.15.3**, and stable remains **0.12.2**.

The numbered wizard, hidden next actions and folder-setup lessons are being replaced with Home → Editor → Build / Share. The connected main action will build and upload together. Existing work stays preserved. The earlier 0.15.3 interface remains in use until verified delivery.
<!-- /project-experience -->

<!-- simple-skill-plugin-flow -->
## Clearer skill and plugin workflow — November 3, 2026

**Preview 0.15.3 is published and verified. Stable remains 0.12.2.** See Release Notes for the reviewed source/build and actual verification limits.

Start now offers **Create a skill** and **Build a plugin**. A skill is its instructions and supporting files; a Claude plugin is a bundle containing one or more skills. Choose the task first, open or create the skill content, check it, then review and save the chosen package. The plugin route keeps plugin output selected and shows its bundle details at review. Optional publisher details and repository locations are collapsed.

Saving a skill or plugin locally does not need GitHub. Repository errors describe upload setup; they do not prevent local creation or packaging. A newly selected workbench does not acquire another folder's repository automatically. Existing accepted repositories retain their exact data boundary. Installing a saved plugin into Claude remains a separate action.
<!-- /simple-skill-plugin-flow -->

<!-- existing-repository-recovery -->
## Existing repository recovery — November 3, 2026

**Earlier preview 0.15.2 was published and verified. Stable remains 0.12.2.** The public catalog flags and downloaded extension payload were checked against the reviewed build. This does not establish the version loaded on every user computer.

Preview 0.15.0 could reject an existing saved repository setup and remain on “Waiting” after folder selection. The repair restores the ordinary Create/Open → Edit → Check → Submit workflow for explicitly configured, previously connected repositories. Managed-workbench setup remains optional; existing repositories and drafts are not moved or converted.

Use the Git repository root containing `.git` as the local repository and its root GitHub address as the remote. A skill/version folder and a GitHub `tree/` or `blob/` page are not repository settings. Do not add setup markers or move existing skills to bypass the error. See [the recovery troubleshooting guidance](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting#existing-repository-missing-or-workbench-selection-waits).

A running build, installed profile entry, and public channel are separate states. Stay in the profile you intend to use and check its installed version; a later gallery install can replace a local test package.
<!-- /existing-repository-recovery -->

<!-- pre-release-0.15-status -->
## Earlier preview 0.15.0 delivery — November 3, 2026

**Earlier public pre-release 0.15.0 was published and verified.** See Release Notes for the exact build and verification evidence. Production remains on its separately verified release; check your installed version in VS Code.

[Plugin exports and archiving](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) explains the new workflow and its limits. Earlier dated release evidence below is retained as history.
<!-- /pre-release-0.15-status -->

SkillJetty by DAF-TECH helps you create, edit, check, package and share portable Agent Skills in VS Code.

## Earlier release status — November 1, 2026

**Branding correction is incomplete:** stable 0.12.2 and preview 0.13.2 deliver the corrected public copy, but VS Code's visible technical **Identifier** still uses the legacy publisher identifier. Changing the publisher display name or README does not change that field. No identifier rename, listing transfer or automatic migration has been completed. See [the incident note](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting#the-identifier-still-shows-the-legacy-publisher).

The **DAF-TECH** publisher has now been created, and Marketplace support has been contacted. We are waiting for Microsoft's answer about a supported transfer; its availability and preservation of updates/history are not yet confirmed. The existing listing and channels remain unchanged, and no replacement listing is being pursued while that answer is pending.

- **Stable: 0.12.2.** Includes the fix for a false commit-content mismatch when replacing a version moves unchanged files.
- **Public pre-release: 0.13.2 is published and Marketplace-validated.** Its gear consolidates the work-folder and preview repository settings, with a read-only workbench summary and explicit Command Palette actions. The new versions correct public branding; their runtime matches stable 0.12.1 and preview 0.13.1 respectively.

The public package matched the reviewed artifact and the listing's **AI** category was verified. Both VS Code channel-switch actions were enabled using fresh catalog data and isolated installed fixtures. This does not establish which version is installed on your computer.

The repair corrects Marketplace version ordering after stable 0.12.1 became newer than preview 0.11.13. This was a channel-delivery problem; it is not evidence that your skills or GitHub repository are corrupted.

## Find your next step

- [Start with Extension Settings for your version](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup): **SkillJetty's gear → Extension Settings**. Preview 0.13.1 adds its two repository fields here; stable 0.12.1 and older preview 0.13.0 retain four fields and separate workbench repository setup.
- [Concepts and Folders](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders): understand the difference between your work folder, local Git repository and GitHub destination.
- [Getting Started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started): create or open a skill, check it, save a package, and submit it for review.
- [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup): every declared setting, defaults, path examples, Verify versus Pull, and safe ignore guidance.
- [Repository Layout](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Repository-Layout): annotated folder trees and diagrams from original input through draft, release, upload and PR.
- [Optional Ctrl+Shift+P examples](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Command-Palette-Walkthrough): exact VS Code commands, settings JSON and the workbench buttons that follow.
- [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels): choose stable or preview and understand the current channel repair.
- [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting): sign-in, missing preview controls, submission errors, and recovery.
- [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes): what changed and what is still pending.

Install **SkillJetty by DAF-TECH** from the [official Marketplace listing](https://marketplace.visualstudio.com/items?itemName=DavidFarris.skill-builder).

Catalog and isolated-fixture verification do not establish which version is installed on any particular computer or human acceptance in your environment. Check the version and selected channel in VS Code.

This wiki records confirmed delivery separately from work in progress. See the [maintainer update procedure](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Maintainer-Update-Procedure) for how release notices are kept current. The [source changelog](https://github.com/Mr-GraphnStaff/Skill-builder/blob/main/CHANGELOG.md) preserves the implementation history.

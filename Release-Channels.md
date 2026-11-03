# Release channels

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

**Identifier migration remains unfinished.** The branding-copy updates below do not change VS Code's visible technical Identifier. Stable and preview remain on the existing listing; no new listing, transfer or automatic migration has been completed. Channel verification below concerns the current listing, not acceptance of a future identity migration.

**Earlier delivery — November 1, 2026:** stable **0.12.2** and public preview **0.13.2** are branding-only follow-ups to 0.12.1 and 0.13.1. Their runtime is unchanged. The preview gear setup remains preview-only; stable retains its prior setup. Check your installed version separately in VS Code.

**Public catalog verified at 22:17:23 UTC:** 0.12.2 is validated stable without the pre-release flag; 0.13.2 is the validated latest pre-release. Both downloaded packages matched their reviewed artifacts. At **22:17:13 UTC**, fresh-catalog checks using VS Code's actual channel-action logic enabled **Switch to Pre-Release Version** for an isolated stable fixture and **Switch to Release Version** for an isolated preview fixture. This does not prove either version is installed on your computer.

**Previous delivery check:** at **20:47:11 UTC**, VS Code's channel-action logic using the then-fresh public catalog enabled **Switch to Pre-Release Version** for an isolated stable-installed fixture and **Switch to Release Version** for an isolated preview-installed fixture. That check covered preview 0.13.1 and stable 0.12.1. It is historical automated fixture evidence, not observed actions on home or work computers or acceptance of the newer branding packages.

Both channels are versions of **SkillJetty by DAF-TECH** on the same [Marketplace listing](https://marketplace.visualstudio.com/items?itemName=DavidFarris.skill-builder). A preview is not a separate product listing.

## Why the preview option disappeared

Stable 0.12.1 became numerically newer than preview 0.11.13. An older preview remaining in version history did not ensure that VS Code would continue offering the intended channel switch.

VS Code considers version ordering when delivering updates, including across release and pre-release channels. SkillJetty's published repair uses preview 0.13.0, which is newer than stable 0.12.1. See [Microsoft's pre-release extension guidance](https://github.com/microsoft/vscode-docs/blob/main/api/working-with-extensions/publishing-extension.md#pre-release-extensions).

This was a release-numbering and delivery mistake. It does not by itself indicate damaged skill files, a corrupted Git repository, or a GitHub authentication failure.

## Choose a channel

Open the SkillJetty extension details in VS Code. Check the displayed version and the selected release/pre-release state. Use **Switch to Pre-Release Version** or **Switch to Release Version** when VS Code offers it. Reload when VS Code requests it.

If the preview switch is absent, refresh the extension details and compare your installed version with this page's status and [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes). Report persistent differences with your VS Code version and selected profile. Do not delete your work folder or reinstall repeatedly to work around version ordering.

Stable and preview work data remain separate. SkillJetty does not automatically migrate your drafts, repository choice or local-UAT data between channels. Check the selected work folder and repository settings after changing channels. Keep your own backups before deliberately moving work.

## What release verification means

We distinguish a built package, a published Marketplace version, validated channel metadata, an isolated smoke check, and a version running on your own computer. A release announcement cannot establish the installed version on every user's machine.

Maintainers must keep the next preview numerically newer than stable before a stable update would overtake it, and verify real Marketplace channel flags and switch eligibility after publication. See [Maintainer Update Procedure](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Maintainer-Update-Procedure).

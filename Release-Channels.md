# Release channels

**Next preview candidate: 0.13.1 is pending verification/publication.** Its settings/gear consolidation applies only to preview. Stable remains 0.12.1; the last confirmed public preview below remains 0.13.0 until a newer catalog entry is validated. Do not infer installation on your computer from this candidate notice.

**Status verified November 1, 2026:** stable **0.12.1** is the current production release. Public preview **0.13.0 is published and Marketplace-validated**. The latest preview flag and retained stable version were checked. VS Code's **Switch to Pre-Release Version** action was enabled for an isolated stable fixture, and **Switch to Release Version** was enabled for an isolated preview fixture. The previous preview was **0.11.13**.

Both channels use the same public identity, **DavidFarris.skill-builder**, and the same [Marketplace listing](https://marketplace.visualstudio.com/items?itemName=DavidFarris.skill-builder). A preview is not a separate product listing.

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

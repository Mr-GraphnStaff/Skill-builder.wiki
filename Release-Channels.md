# Release channels

> **November 25, 2026: 0.15.8 upload confirmed; catalog verification pending.** Tests, reviews, exact-artifact installation checks and protected approval passed. The public package matches the approved build. [Read-only reconciliation 1207](https://dev.azure.com/DAF-TECH/SkillJetty/_build/results?buildId=1207) is checking visibility without another upload. The catalog-verified versions below remain current until then.

> **Delivery status — November 22, 2026.** The Marketplace catalog confirms both channels below.

| Channel | Latest version | Public delivery |
|---|---|---|
| Pre-release | 0.15.7 | Validated pre-release. The public extension payload matches the reviewed build. |
| Stable | 0.12.3 | Validated stable release. |

Pre-release 0.15.7 is newer than stable 0.12.3, preserving catalog eligibility to switch channels under `DavidFarris.skill-builder`. Check the active VS Code profile for the loaded version.

## What each channel contains

Use **Connect repository**, enter the GitHub address, select an existing local copy or confirm a new clone, and review the complete mapping. Preview 0.15.7 can connect a repository containing its Git-excluded private workbench.

Stable has the established skill interface. Preview adds **Open a plugin folder** for editing, Claude packaging, and GitHub review.

## Change channels in VS Code

Open SkillJetty's extension details and choose **Switch to Pre-Release Version** or **Switch to Release Version**, when available. Channel selection applies to that VS Code profile. It does not move drafts or establish which version an already-open window has loaded.

Save your work, update the intended channel, then use **Developer: Reload Window**. Check the version shown by SkillJetty. Public catalog verification and isolated test installation do not prove that your home or work computer has updated.

See [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) for exact builds, package hashes and checks. Earlier 0.15.5 delivery and retry evidence remains in the historical notes.

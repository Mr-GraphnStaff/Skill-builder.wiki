# Release channels

## November 26, 2026: plugin import preparation fix pending

Opening a plugin archive in pre-release 0.15.8 unpacks a complete editable copy, but immediately opens plugin.json and can hide the repository preparation action. If this happens, return to **Your project** in the SkillJetty workbench, then choose **Export or upload this plugin** and **Submit to GitHub for review**. Use the already imported copy.

A local 0.15.9 candidate keeps the unpacked plugin visible, shows its editable folder, and offers **Submit to GitHub for review** directly. It checks and packages the complete plugin before confirming the destination. **Edit plugin files** opens its folder and manifest explicitly. Candidate validation is in progress; 0.15.9 has not been published or installed for users. Existing archives and drafts are preserved.

> **Delivery verified — November 25, 2026, 13:16:22 UTC.** The public catalog identifies **0.15.8** as validated pre-release and latest preview; stable remains **0.12.3**. The latest-only catalog query offers 0.15.8. The public package exactly matches the approved CI1206 artifact.


| Channel | Latest version | Public delivery |
|---|---|---|
| Pre-release | 0.15.8 | Validated pre-release. The public extension payload matches the reviewed build. |
| Stable | 0.12.3 | Validated stable release. |

Pre-release 0.15.8 is newer than stable 0.12.3, preserving catalog eligibility to switch channels under `DavidFarris.skill-builder`. Check the active VS Code profile for the loaded version.

## What each channel contains

Use **Connect repository**, enter the GitHub address, select an existing local copy or confirm a new clone, and review the complete mapping. Preview 0.15.7 can connect a repository containing its Git-excluded private workbench.

Stable has the established skill interface. Preview adds **Open a skill or plugin file**, **Open a plugin folder**, and **Export or upload this plugin**. Bundle builds offer **Replace this version**; plugin-folder actions offer **Replace this version on GitHub**.

## Change channels in VS Code

Open SkillJetty's extension details and choose **Switch to Pre-Release Version** or **Switch to Release Version**, when available. Channel selection applies to that VS Code profile. It does not move drafts or establish which version an already-open window has loaded.

Save your work, update the intended channel, then use **Developer: Reload Window**. Check the version shown by SkillJetty. Public catalog verification and isolated test installation do not prove that your home or work computer has updated.

Read-only reconciliation [1207](https://dev.azure.com/DAF-TECH/SkillJetty/_build/results?buildId=1207) succeeded for original upload build 1206, without another upload. The original build retains its catalog-timeout failure.

See [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) for exact builds, package hashes and checks. Earlier 0.15.5 delivery and retry evidence remains in the historical notes.

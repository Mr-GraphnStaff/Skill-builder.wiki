# Release notes

## November 26, 2026: plugin import preparation fix pending

Opening a plugin archive in pre-release 0.15.8 unpacks a complete editable copy, but immediately opens plugin.json and can hide the repository preparation action. If this happens, return to **Your project** in the SkillJetty workbench, then choose **Export or upload this plugin** and **Submit to GitHub for review**. Use the already imported copy.

A local 0.15.9 candidate keeps the unpacked plugin visible, shows its editable folder, and offers **Submit to GitHub for review** directly. It checks and packages the complete plugin before confirming the destination. **Edit plugin files** opens its folder and manifest explicitly. Candidate validation is in progress; 0.15.9 has not been published or installed for users. Existing archives and drafts are preserved.

## Preview 0.15.8 — November 25, 2026 (publicly verified)

- Open Claude-format `.plugin` and plugin ZIP archives from Anthropic and other authors. Original archive bytes are retained; the complete editable copy preserves commands, agents, hooks, connectors, metadata and binary assets. Imported scripts are not executed.
- After editing in VS Code, use **Export or upload this plugin** for the same copy. Unpacked plugin folders remain supported.
- Choose **Replace this version on GitHub**, or **Replace this version** in a bundle build, to reuse an existing version or explicitly select an older one. Earlier packages and upload/review receipts remain recoverable, and normal Git commits preserve earlier repository content. A pull request still needs review and merge.
- Package inspection independently rejects private plugin imports, drafts and exports.

Source [076f8ed](https://github.com/Mr-GraphnStaff/Skill-builder/commit/076f8ed0af3264a2ff22e223df845dbc63b65afc), [Azure build 1206](https://dev.azure.com/DAF-TECH/SkillJetty/_build/results?buildId=1206), [release task 420](https://dev.azure.com/DAF-TECH/SkillJetty/_workitems/edit/420). Focused local verification: 33 passes, no failures, one platform skip; production dependency audit found no vulnerabilities. Full committed CI1206 verification passed: 576 tests passed, zero failed and one platform skip. Ten scripted exact-artifact native checks passed; 203 installed payload files match the reviewed VSIX. Production dependency audit found zero vulnerabilities; the high-severity build-tool gate passed with six moderate findings retained for follow-up. Protected approval was recorded. Build 1206 uploaded the version once at 13:05:11 UTC; every public payload read matched the artifact, but catalog visibility exceeded its five-minute verification window. Build 1206 retains that failed verification result. [Read-only reconciliation 1207](https://dev.azure.com/DAF-TECH/SkillJetty/_build/results?buildId=1207) succeeded at 13:14:24 UTC, verifying the original source/build/artifact and public catalog without uploading again. This does not establish human UAT, live Claude execution or existing home/work installations. Latest validated preview is **0.15.8**; stable is **0.12.3**.

**Independent anonymous verification — 13:16:22 UTC:** public 0.15.8 is validated/latest pre-release; stable is 0.12.3; latest-only lookup offers preview; numeric ordering preserves catalog channel-switch eligibility. Public VSIX bytes and installed payload match CI1206 exactly. SHA-256: `cdab8cd982b3f152b92a3bf4705cc5ac6cf89c1f9c2eaae89f08ad9dd56b77ef` (869,469 bytes). Independent QA/accessibility and security reviews found no release blocker. Six moderate packaging-tool findings are tracked in [421](https://dev.azure.com/DAF-TECH/SkillJetty/_workitems/edit/421); affected tools are absent from the shipped VSIX. Human UAT remains [355](https://dev.azure.com/DAF-TECH/SkillJetty/_workitems/edit/355). No existing home/work installation or live Claude execution is claimed.

## Preview 0.15.7 — November 22, 2026

Choose **Open a plugin folder** to import an editable copy, save a ZIP for manual Claude upload or a Cowork `.plugin` archive, or submit the complete plugin to GitHub for review. The preview also allows a private workbench inside an existing repository after checking that Git excludes it.

Azure DevOps [build 1195](https://dev.azure.com/DAF-TECH/SkillJetty/_build/results?buildId=1195) built source `b1258c9b876c00f17176d5cb64cb1a94dc47b27e`. The verified public payload matches the reviewed build. Stable remains 0.12.3. See [Release Channels](Release-Channels) for channel availability.

CI recorded 573 passing tests, one platform skip, and successful dependency audits. The public VSIX is byte-for-byte identical to the approved artifact. Its SHA-256 is `dd444b65b35d7030bcb5a19430f16f4f68d76ea1fd92a73d743ed0c7229baf06`. The original upload succeeded on its first attempt. The catalog became visible after the publishing run's verification timeout.

## Repository connection repair — November 9, 2026

> **Delivery status — November 9, 2026:** Stable **0.12.3** and preview **0.15.6** are published and publicly verified. Both include the guided repository connection repair.

**Connect repository** and **Change connection** now open a guided flow instead of generic Settings. Enter a GitHub repository, choose an existing local copy or confirm a new clone, and review the exact **workbench folder / local repository / remote repository** mapping. The local repository is separate from the workbench. Full paths remain visible.

A connection is activated only after the complete pair is verified. Canceling, a mismatched origin, failed authentication, clone failure, changed settings or another window's changed connection preserve the previous accepted pair. Cloning across volumes is verified before activation; a competing destination is not overwritten. If cleanup is busy, the error retains the original clone failure and identifies retained temporary material.

Connecting an existing local copy does not pull its files, move drafts or upload packages. **Sync repository**, **Open skill from repository**, account sign-in/switching, local package saving and explicit sharing remain distinct actions. Earlier receipts retain their original destination. Stable keeps its established skill interface; preview keeps its existing plugin/bundle features.

### Preview 0.15.6 — publicly verified

- Reviewed build **1085**, source [4803f8c](https://github.com/Mr-GraphnStaff/Skill-builder/commit/4803f8c7b2bd6daa92eaf2cd71cff8eb0bc06339).
- SHA-256: `a00c7d5d1a3aa9bc7ba3e4e2bd43113c4a191b1b480a6035779faa73444e6835`.
- CI: **557 tests**, **556 passed**, zero failed, one platform skip.
- Independent security: **17/17 checks**, with **198 payload files** matching the reviewed package.
- Exact-VSIX isolated Extension Host verification: **7 native checks passed**, with **zero Settings opens** from the connection actions.
- The upload occurred once. Build 1085 retains its initial catalog-verification timeout. Read-only reconciliation **1088 succeeded**, confirming the original public package without another upload.

Native dialogs, authentication responses and default-branch responses were scripted; Git operations used owned local fixture repositories. These checks do not establish live GitHub sign-in, human GUI/screen-reader acceptance, or installation on the user's work PC.

### Stable 0.12.3 — publicly verified

- Build **1087**, source [49a7351](https://github.com/Mr-GraphnStaff/Skill-builder/commit/49a735107c6dfa3b89027e9e865b1321a17da71c).
- SHA-256: `bf444464679a74b76f68c21d97e21de3137d591ac87d3887acabc333b5546f0f`.
- CI: **386/386 passed**, zero failures or skips.
- Independent security: **20/20 checks**, with **183 payload files** matching the reviewed package.
- Exact-VSIX isolated Extension Host verification: **7 native checks passed**, with **zero Settings opens**, exit 0 and **183-file installed parity**. Native dialogs/authentication responses were scripted and Git transport used owned local fixtures; live GitHub sign-in, human GUI/screen-reader acceptance and work-PC installation are not established.
- The upload occurred once. Build 1087 retains its initial catalog-verification timeout. Independent read-only public verification confirmed validated latest stable 0.12.3 and exact approved bytes; no upload was repeated.

**Final public verification — November 9, 23:19:51 UTC:** both packages match their approved SHA-256 values and every installed payload file. The catalog identifies 0.12.3 as validated stable and 0.15.6 as validated preview. Highest validated versions per channel and preview > stable ordering confirm catalog-based switching eligibility; the global-latest query identifies preview only. Neither computer's installed state or human channel-switch UI was checked.

No repository, draft or package migration is part of this repair. The preview 0.15.5 merged-upload retry behavior and its separately recorded custom plugin-only notes limitation remain unchanged below.

## Earlier releases

## Preview 0.15.5 — continue after a merged upload

Published and publicly verified on November 3, 2026. Stable remains 0.12.2.

Public validation was observed at **01:49:40 UTC on November 4** (November 3
locally). The public package exactly matches CI **1013**, source
`f50bfde2a2638c6b4fbd41ea98d9aa4084ab88c4`, SHA-256
`b0395a4606eb62d9e2802e62c424d2dc0991163324b1db2eba859e2704c7fc08`.
CI passed **505 tests**, zero failures, one platform skip. The original upload
job retains its catalog-deadline failure; read-only reconciliation **1014
succeeded**, with publishing disabled. There was one upload. Independent exact
package security, 196-file installed parity, 38 native transitions and seven
required retry criteria passed. An eighth case records the separate custom-notes
limitation below. Default was installed from the official gallery; its open
window was not reloaded. Other profiles and production remain unchanged.

A Both submission now recognizes an unchanged portable skill that GitHub
confirms was already merged, even after its review branch was deleted, and
continues with the pending plugin. The check matches the repository, target
branch, PR and exact uploaded commit. A cached merge result or failed GitHub
check is insufficient. Existing packages and receipts are preserved; the old
portable upload is not repeated.

After updating, save your work and run **Developer: Reload Window** in VS Code.
Confirm SkillJetty shows **Installed pre-release 0.15.5**. On Home, open the built
plugin with **Edit plugin**, then **Build / Share**. To retry the preserved ZIP,
set its plugin Version to the already prepared version instead of accepting the
next-version suggestion; choose **Both skill package and plugin ZIP** for a Both
retry. Keep unchanged member versions and use **Build & upload**. Inspect each
export's PR result. Plugin export, GitHub upload, PR merge
and a Claude directory submission remain separate outcomes. Do not delete work
or caches to retry. Local package checks do not prove application runtime behavior.

Automated tests and independent package/native retry checks passed. No actual
user plugin was uploaded during verification; live user retry and human
usability acceptance remain unverified.

Known separate limitation: reopening a plugin with custom plugin-only release
notes can regenerate different notes and refuse to reuse that immutable version.
The old ZIP is preserved and nothing uploads. Restore the original release notes
explicitly before attempting that same version; do not delete the saved package.




## Preview 0.15.4 — simple build space and Git workflow

**Build space → Local repository ↔ Remote repository.** Home shows existing work,
the editor leads directly to Build / Share, and the main connected action builds
and uploads together. Sync repository is visible. A missing default local Git copy
is prepared on first upload or Sync. Existing files and explicit connections are
preserved; no folder rearrangement is required. Saved plugins reopen directly with
their name and included skills. Required choices and next actions stay visible.

Public validation was independently observed at **22:19:43 UTC on November 3**.
At that observation, preview **0.15.4** was validated and latest; stable was **0.12.2**. The public VSIX
exactly matches CI **1008**, source `26f058d71f250a9808a08a9fb8f12e996199e69b`,
SHA-256 `3cb005e6b52edf12f29a48020ea022fe2fd91ecf6af3948da924ed285260529b`.
The upload succeeded once at 22:13:22 UTC. CI1008 retains its failed catalog-deadline
result; independent public catalog/payload verification subsequently passed.
Read-only reconciliation **1009 succeeded**, checking that original upload with
publishing disabled. No second upload was requested.

CI ran 491 tests: **490 passed, zero failed, one Windows-only case skipped on Linux**.
Production audit found zero vulnerabilities; packaging tooling reported six moderate
findings and passed the configured gate. Independent exact-artifact security review
passed. The installed artifact passed **38 native transitions**, three binary-preserving
plugin exports/reopens, **10 browser workflows** including narrow layouts, and **four
backend regressions**. All **196 payload files** matched the reviewed package.
Git cloning, commits and pushes in the backend regression use an owned local fixture
remote; GitHub API responses are simulated. Live GitHub upload, human GUI, screen-reader
and Claude/Gemini application acceptance remain unverified.

The actual Default profile was updated from the official gallery to 0.15.4, preserving
pre-release and pin preferences. Its open window was not reloaded. The Beta profile
and other devices were not updated by this verification. No user skill upload, reset,
folder migration or global Git trust change was performed.

[Start here](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) ·
[Connect and Sync](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup)

<!-- project-experience -->
## Project experience — November 3, 2026

Preview **0.15.4 is published and verified**. Stable remains **0.12.2**. See [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) for verification and its limits.

Home shows your work automatically. Required choices and next actions are visible. Build / Share runs the structural checks and offers build-and-upload directly for a connected repository. Existing files and connections are preserved.
<!-- /project-experience -->

## Preview 0.15.3 — verified delivery, November 3, 2026

Start offers **Create a skill** and **Build a plugin**. Plugin review leads to
**Save plugin ZIP**; GitHub upload is optional. Plugin names and suggested versions
update without interrupting typing or losing the first Save click. Local repository
skills open without an online check. Explicit workbench selections are remembered
for their VS Code workspace, subject to unchanged folder settings and a valid boundary.

Public validation was independently observed at **20:32:48 UTC**. Preview **0.15.3**
is the validated latest pre-release; stable remains **0.12.2**. The public VSIX exactly
matches CI build **1002**, source `77a9453da3da096870ea5b10c3a9eaae0c6be3e3`,
SHA-256 `b42064865bbab93825b31e6d7b3c8d749c200e9b388aaa1b3a9661b665b7eced`.
Its original upload succeeded once; build 1002 remains failed because catalog
validation exceeded its deadline. Read-only reconciliation **1003 succeeded**
without another build or upload.

CI: 470 tests passed, zero failed, one Windows-only case skipped on Linux.
Production dependency audit found zero vulnerabilities; packaging tools reported
six moderate findings and passed the configured gate. Independent exact-artifact
security review passed. Scripted native Windows checks passed 35 transitions and
three first-save plugin ZIPs; eight browser integration cases passed against the
exact installed artifact. All 196 installed payload files matched. Both channel
switch actions passed the bounded runtime/catalog check.

The Default profile was updated from the official gallery to 0.15.3, preserving
its pre-release and pin preferences; its open window was not reloaded. These
checks do not establish human GUI, screen-reader, live GitHub sign-in/upload, or
Claude/Gemini application acceptance. Existing user repositories and drafts were
not moved, reset, pulled or migrated. See [Getting Started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started)
for the short plugin workflow.

<!-- simple-skill-plugin-flow -->
## Clearer skill and plugin workflow — November 3, 2026

**Earlier preview 0.15.3 was published and verified. Stable remains 0.12.2.** See Release Notes for the reviewed source/build and actual verification limits.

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

## Preview 0.15.2 — existing repository recovery

Restores accepted existing repository setups without managed-workbench conversion, makes managed setup optional for those setups, preserves exact-root and worker/credential boundaries, repairs picker/error queue handling, and explains repository-root versus skill-folder settings. The header reports the installed build. See the current recovery status above for whether public delivery is verified. Native human GUI and screen-reader acceptance are not implied by automated checks.


<!-- pre-release-0.15-status -->
## Earlier preview 0.15.0 delivery — November 3, 2026

**Earlier public pre-release 0.15.0 was published and verified.** See Release Notes for the exact build and verification evidence. Production remains on its separately verified release; check your installed version in VS Code.

[Plugin exports and archiving](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) explains the new workflow and its limits. Earlier dated release evidence below is retained as history.
<!-- /pre-release-0.15-status -->

## Public preview 0.15.0 — November 3, 2026

**Verified publicly at 16:21 UTC:** 0.15.0 is the validated latest pre-release;
stable remains 0.12.2. Select **Switch to Pre-Release Version** on the existing
SkillJetty listing in VS Code. These checks do not establish your installed or
loaded version in any existing home/work profile.

At Submit choose **Portable skill**, **Claude plugin**, or **Both**. Plugin
bundles can include multiple authored skills and have an independent name,
description and version. Member files remain unchanged. Optional Gemini App
ZIPs include compatibility reports. Public-directory preflight reports known
size/metadata issues; organization deployment and directory approval remain
manual. The managed workbench confines extension-owned work, and reviewed local
archive/restore preserves older releases with hashes and recovery receipts.

Active plugin source uses the stable path `Plugins/<name>/source`. Local
archiving protects the newest saved versions, drafts and pending uploads. It
does not clean legacy GitHub folders or shrink an oversized active database.

Build **988** packaged [source b834fda](https://github.com/Mr-GraphnStaff/Skill-builder/commit/b834fdabc4823c6a741bbf76d5a2cc72afd9454c).
All **415 CI tests passed**, with no failures/skips. Production audit found zero
vulnerabilities; the existing packaging-tool chain had six moderate findings and
no high/critical findings. Independent package security review passed. Independent
isolated installation matched **194 payload files**; the real VS Code Insiders
Extension Host passed multi-skill Both/Gemini export and archive/restore checks.
The generated plugin passed the official Claude CLI's strict local validation.

The upload succeeded once. Build 988's catalog verification exceeded its window
and remains failed; **read-only reconciliation 989 succeeded**, checking that
original artifact without repeating the upload. An independent public download
matched both the exact package bytes and installed payload. SHA-256:
`faac47898d3e01d8920f1eb4a66a85e9c6acae6fa762c704330d94005ce3c02f`.

Both channel-switch actions were enabled in isolated fixtures using the actual
VS Code Insiders action class and fresh public latest-channel metadata. This is
automated eligibility evidence, not observed human GUI acceptance. Human
screen-reader/UAT, live SSO and Claude/Gemini tenant execution were not performed.
Physical link fixtures were unavailable on the Windows P: drive; the Linux CI
suite had no skips. The packaged README/changelog were prepared before the
publication checks; current verified delivery status is recorded here.

## Stable 0.12.2 and public preview 0.13.2 — November 1, 2026 — branding correction

**Scope correction:** these releases fix public promotional copy, not the visible technical **Identifier**. That field still uses the legacy publisher identifier. The broader identifier migration is unfinished; no listing rename/transfer or automatic user migration has occurred. Existing releases and updates remain on the existing listing while a supported migration path is investigated.

The new stable and preview packages correct public copy to **SkillJetty by DAF-TECH**. The personal brand is **SeñorFarris** (ñ, no space); product branding uses **DAF-TECH**. Technical publisher identifiers, Marketplace links, settings and command names remain compatible.

These are documentation/branding-only package updates. Independent byte comparisons confirmed every runtime file matches stable 0.12.1 and preview 0.13.1 respectively. No settings, draft or repository data are migrated. Preview 0.13.2 retains the gear setup and eight commands introduced in 0.13.1; stable 0.12.2 retains its four-field setup and separate workbench repository controls.

Build **982** passed **335 tests** for [stable source 792c7ba](https://github.com/Mr-GraphnStaff/Skill-builder/commit/792c7ba557c9a007a85c7a6a2c6393d5ab265ad8). Build **981** passed **359 tests** for [preview source 3967ab5](https://github.com/Mr-GraphnStaff/Skill-builder/commit/3967ab50570c49e0c966f3907d5b27fd185c7ea6). These checks do not establish installation or human acceptance on your computer.

**Public delivery verified November 1 at 22:17:23 UTC:** stable **0.12.2** is validated without the pre-release flag, and **0.13.2** is the validated latest public preview. Both public ZIPs and payloads match their reviewed artifacts. The category is **AI**, the publisher display is **SeñorFarris**, and both versions' public description pages use **SkillJetty by DAF-TECH**. Independent checks also retrieved both versions' public description, changelog and license: the changelogs preserve the ñ in SeñorFarris and the licenses credit DAF-TECH.

| Package | Verified public SHA-256 |
|---|---|
| Stable 0.12.2 | `79a0fd82a1aab3ce8a01f6426fc9955653315222811ff7d8752ced8aa88fe596` |
| Preview 0.13.2 | `bc023313b47d0796d09a603366ba2b9d38a39abcdecc602837e06066b6d3f7db` |

Both VS Code channel-switch actions were enabled in isolated installed fixtures using fresh public catalog data at **22:17:13 UTC**. These automated checks do not establish installation on home/work computers or observed human GUI acceptance.

**Delivery-job limitation:** the stable job was canceled after its uploaded bytes had been verified, while it was waiting for catalog validation, to free the CI agent. The preview uploaded once and its catalog wait timed out. The final read-only checks above confirmed both validated releases; neither outcome required another upload. A job's final status alone therefore does not describe the final public delivery state.

The entries below preserve the earlier releases and their original verification evidence.

## Public preview 0.13.1 — November 1, 2026 — settings in the gear

Public preview **0.13.1** is published and Marketplace-validated. Stable stays **0.12.1**. Check your installed version separately in VS Code.

- Work-folder, preview repository URL and local repository path are configured through VS Code Extension Settings; the workbench shows a compact read-only summary and a gear instead of duplicate setup forms.
- Two preview-specific repository settings preserve existing saved associations when unset; explicit empty URL disconnects sharing, and explicit empty local path disables local reuse. Settings saving performs no network action or automatic data move.
- Explicit Palette commands handle sign-in, verification, pull, repository-skill opening and repository creation. Creating a repository does not select it automatically.
- Changed configuration requires a fresh sharing summary and is checked again before remote writes. An active draft retains its original work folder until you save and reopen the workbench.
- The public Marketplace listing's **AI** category was verified after publication. This changes the extension's listing category, not the contents of your skills or a claim that Sanity check runs an AI model.

**Build evidence:** Azure run **978** passed **359 tests**. The reviewed package came from [source ac197a4](https://github.com/Mr-GraphnStaff/Skill-builder/commit/ac197a4e9effad0ba30b883c6ed01f0193150f6f), with SHA-256 `d92b56660c400cb2c5e226100a5b45ae8b3659d9c8cc6fc3e09642b552801bd4`. Fresh isolated native activation and settings/preservation checks passed. These are scoped automated checks, not user acceptance or proof of installation on home/work computers. See [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) for the version-specific walkthrough.

**Public delivery verified November 1 at 20:47:04 UTC:** Marketplace reports 0.13.1 as the validated latest pre-release and retains stable 0.12.1. The downloaded public ZIP and its payload matched the reviewed artifact above, and the public category is AI. The single upload completed at 20:40:35 UTC; its initial catalog wait timed out at 20:45:45 UTC before the read-only follow-up confirmed validation. No second upload was needed.

**Channel-switch check at 20:47:11 UTC:** VS Code's actual channel-action logic, using the fresh public catalog and isolated stable/preview installed fixtures, enabled both **Switch to Pre-Release Version** and **Switch to Release Version**. This is scoped test evidence, not an observed GUI action or installed-state claim for your computer.

The following entries record earlier deliveries. Preview **0.13.0** and **0.13.1** remain release history; the latest branding follow-up is described at the top of this page.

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


The 0.15.2 pull repair permits unrelated ignored files while rejecting incoming collisions. It inspects and merges the same immutable fetched commit, preserves shared FETCH_HEAD, and aborts if the repository connection, branch or starting HEAD changes during the operation.


### Preview 0.15.2 verification evidence

Build 997 uploaded once at 18:57:23 UTC, then its Publish step failed the five-minute catalog deadline. That failed result is retained. Read-only reconciliation build **998 succeeded** against the original 997 artifact, with publishing disabled. The independent fresh catalog and exact public bytes passed verification at 19:05:19 UTC. No second upload occurred.

Pipeline 12 build 997 packaged source `9dada073445b2ce4661c31a2bc61f8a2fbb7b414`; reviewed VSIX SHA-256 `143d2f98a06051c60c9ca00f244f25b54002eb0d1ebd1da83aec486ef9f8861e`. CI: 441 passed, zero failed, one Windows-only skip, with focused Windows real-Git checks covering the skipped collision behavior. Production dependency audit: zero; development packaging tools: six moderate findings and no high/critical findings. Independent package security and exact 196-file installed parity passed. Scripted native Extension Host checks covered restored existing-workspace startup plus create/import/check/save-package workers and managed defaults. A malformed QA catalog caused an earlier failed attempt; it was retained and corrected before the fresh successful run. These are automated native checks, not human GUI or screen-reader acceptance, live GitHub authentication, or an actual user-repository Pull. The public downloaded payload and latest channel flags were independently verified after the single upload.

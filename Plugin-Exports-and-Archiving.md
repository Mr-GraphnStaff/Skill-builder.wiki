# Plugin exports and local archiving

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

## Build a plugin in preview 0.15.3

1. Choose **Build a plugin** at Start.
2. Open a `.skill` package, a folder containing `SKILL.md`, or a saved skill. With an accepted local connection, **Choose a skill from your repository** opens its folder picker without an online check.
3. Check the skill, then choose **Review plugin**.
4. Review the plugin name, description and included skills. Click **Save plugin ZIP** to create it locally. The version is suggested automatically; publisher details are optional.

GitHub is not required. The saved ZIP appears at Done; installing it into Claude is a separate step. **Upload to GitHub (optional)** is a separate action. In **Save as**, choose **Both skill package and plugin ZIP** only when you also want the portable skill package.

In preview 0.15.2 and earlier, the export choice was available only at Submit; those older steps do not describe the new task-first workflow. Consult the status above for current availability.

The plugin contains `.claude-plugin/plugin.json`, a bundle README, and unchanged member skills under `skills/<name>/`. Bundles have their own version and member hashes. Both prepares all requested packages before any upload and uses separate review branches/PRs. Done lists each result. A partial upload remains partial; check recorded PRs before retrying. Review and merge each exact submission explicitly.

## One active plugin folder

The repository holds the current release under `Plugins/<name>/`; the installable/plugin-directory path is `Plugins/<name>/source`. A higher bundle version updates that stable folder through a PR after verifying the existing active release. Same-version drift and downgrades are refused. Prior contents remain in Git history and local saved releases. Portable-only repository paths are unchanged.

Point Claude's portal at the folder containing `.claude-plugin/plugin.json`, not a skill's version-history parent or a `.skill` archive. Existing legacy layouts require a separate reviewed migration; normal export does not clean or adopt arbitrary folders.

## Directory readiness and databases

Local preflight reports known README/license/name/metadata findings, exact files at or above the public directory's 5 MiB threshold, and file-size/count/binary policy holds. It preserves every skill byte, including databases. A valid private organization export can have public-directory blockers. An icon path must reference an existing bundled image; listing URLs use HTTPS.

Name availability, full repository/ancestor checks, executable behavior, data handling, privacy applicability, portal validation, security scans and directory approval remain separate. SkillJetty does not certify them or automatically submit compliance acknowledgements. Human/portal review is required. See [Anthropic's checklist](https://claude.com/docs/plugins/pre-submission-checklist).

No database is converted, deleted, fetched or moved to an external service. A future local-runtime database variant requires a deliberate source change and verification of the target's writable storage and persistence.

## Gemini App ZIPs

An optional Gemini App ZIP places SKILL.md at its root and preserves source bytes. Documented unsupported files block that export instead of being dropped. Keep the generated compatibility report. Gemini App import and execution in your account remain unverified; Workspace Studio, Cloud Gemini Enterprise and CLI are separate destinations. Organization syncing and deployment remain manual.

## Managed workbench

Create a new workbench or explicitly open an initialized one. Existing ordinary folders are not adopted or migrated automatically. Drafts, repositories, saved versions, plugin-releases, gemini-releases, scratch, recovery and logs stay inside the selected workbench. Configure sharing through the settings gear; use Pull/Verify deliberately. This application boundary is not an operating-system sandbox.

## Review, archive and restore

On Start, Review older saved releases shows eligible local versions and protected items. The newest saved version, draft folders and pending/unverified uploads remain untouched. Explicit confirmation moves reviewed older releases into recovery with inventories and before/after hashes. Incomplete operations remain visible for recovery. Restore verifies hashes, reconciles already-restored matching entries and refuses divergent collisions.

This does not delete GitHub files or rewrite history. Preserve the whole workbench, including recovery. Remote legacy cleanup needs its own inventory, reviewed migration and recovery plan.

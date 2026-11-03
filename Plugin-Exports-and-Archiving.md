# Plugin exports and local archiving

<!-- simple-skill-plugin-flow -->
## Clearer skill and plugin workflow — November 3, 2026

**Preview 0.15.3 is being repaired and verified; it is not yet public. The verified public preview remains 0.15.2, and stable remains 0.12.2.**

The current instructions made plugin creation hard to discover: its choice appeared only at Submit, and optional Git settings dominated Start. A fresh local workbench could also inherit repository settings belonging to another folder. The repair puts Skill versus Plugin at Start, carries the choice through the steps, and keeps GitHub setup separate from local saving. Plugin exports from accepted existing repositories are also being repaired. No repository, draft or workbench is being adopted, moved or connected automatically.
<!-- /simple-skill-plugin-flow -->

Availability: pre-release 0.15.0. Consult Home/Release Channels for verified publication status. Production is unchanged.

At Submit choose Portable skill (default), Claude plugin, or Both. Select a bundle name, description and version; choose the authored drafts to include. Open/import repository skills or restore saved skill versions as drafts before bundling them. Author, license and listing metadata are explicit choices. Never invent a license grant.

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

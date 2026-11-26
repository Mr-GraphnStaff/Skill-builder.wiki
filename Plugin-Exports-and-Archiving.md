# Build and share a plugin

## November 26, 2026: plugin import preparation fix pending

Opening a plugin archive in pre-release 0.15.8 unpacks a complete editable copy, but immediately opens plugin.json and can hide the repository preparation action. If this happens, return to **Your project** in the SkillJetty workbench, then choose **Export or upload this plugin** and **Submit to GitHub for review**. Use the already imported copy.

A local 0.15.9 candidate keeps the unpacked plugin visible, shows its editable folder, and offers **Submit to GitHub for review** directly. It checks and packages the complete plugin before confirming the destination. **Edit plugin files** opens its folder and manifest explicitly. Candidate validation is in progress; 0.15.9 has not been published or installed for users. Existing archives and drafts are preserved.

## Plugin archives and version replacement — preview 0.15.8

**Open a skill or plugin file** accepts Claude-format `.plugin` and plugin ZIP archives from third parties. The archive must contain `.claude-plugin/plugin.json` at its root. Original bytes and their hash are retained in `plugin-imports/`; the complete editable copy lives in `plugin-drafts/`. Unknown manifest metadata, commands, agents, hooks, connectors and binary assets are preserved. Opening a plugin does not execute its scripts.

After editing in VS Code, use **Export or upload this plugin** to export or share that same copy without selecting its folder again. Claude manual plugin uploads accept either ZIP or `.plugin` archives.

Use **Replace this version on GitHub** for an unpacked/opened plugin, or the **Replace this version** checkbox when building a bundle, to reuse the selected version. An explicitly selected older version is also allowed. SkillJetty keeps previous local packages and their receipts under `.skill-workbench/replaced/`; ordinary Git history preserves previous repository content. The update goes to a review branch and still requires a pull request merge. File/path, credential, repository and concurrent-change guards continue to apply.

These changes are published in **0.15.8**, built in [1206](https://dev.azure.com/DAF-TECH/SkillJetty/_build/results?buildId=1206) and publicly verified by read-only [reconciliation 1207](https://dev.azure.com/DAF-TECH/SkillJetty/_build/results?buildId=1207). See [Release Channels](Release-Channels) for channel and installation distinctions.

## Open an existing Claude plugin folder

In pre-release 0.15.7, choose **Open a plugin folder** and select the root containing `.claude-plugin/plugin.json`. **Import and edit** opens a copy in VS Code. **Save ZIP for Claude** prepares a manual upload, and **Save Cowork .plugin file** creates a ZIP with the suffix used for Cowork's in-chat install preview. **Submit to GitHub for review** prepares the plugin and opens or finds a pull request in the connected repository after you confirm the destination.

<!-- project-experience -->
## Project experience — November 3, 2026

Preview **0.15.4 is published and verified**. Stable remains **0.12.2**. See [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) for verification and its limits.

Home shows your work automatically. Required choices and next actions are visible. Build / Share runs the structural checks and offers build-and-upload directly for a connected repository. Existing files and connections are preserved.
<!-- /project-experience -->

Choose **New plugin** on Home, then choose an existing skill or write a new one. In the editor, choose **Build / Share**. Review the plugin name, description and included skills. The version is suggested for you.

With a repository connected, **Build & upload plugin** builds the ZIP and uploads it in one action. **Save locally instead** builds only on this computer. Without a connection, **Build plugin ZIP** is the main action. The ZIP exists when the build finishes; the result shows its actual file and any verified GitHub links. Saving does not install it into Claude.

To continue later, choose **Edit plugin** on its saved build on Home. SkillJetty keeps the plugin name and selected skills, retains newer editable work, restores missing skills from the verified bundle, and suggests its next version. The saved original ZIP remains unchanged.

For a plugin, required name, description, version and included skills are visible. Optional publisher information has its own named dialog. Public-directory requirements have a separate report; they do not block building a private local ZIP. Selected application export errors remain visible. File checks do not prove application compatibility or perform security scanning.

Choose a skill package, plugin ZIP or both under **Package type**. A Gemini App import ZIP can be added separately; its import/runtime behavior still needs testing in the intended account. A GitHub upload opens a review branch and pull request, not an automatic merge or application deployment.

## Older saved builds

Home keeps drafts and saved builds discoverable. **Review older saved releases** prepares an inventory before any archive action. Archiving preserves local recovery records and never deletes GitHub history, newer work or installed plugins. Restore actions are explicit.

[Get started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) · [Connection and Sync](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) · [Release history and verification](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes)

# SkillJetty by DAF-TECH

## Active upload retry issue — November 3, 2026

Preview 0.15.4 can stop a Both submission when an unchanged portable skill was already merged and its review branch was removed. The new plugin package remains local and has not uploaded. Preserve the packages and receipts; deleting caches does not repair this branch check. A fix is being verified. Check the existing PR before retrying; do not create a replacement version just to bypass this message.


<!-- project-experience -->
## Project experience — November 3, 2026

Preview **0.15.4 is published and verified**. Stable remains **0.12.2**. See [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) for verification and its limits.

Home shows your work automatically. Required choices and next actions are visible. Build / Share runs the structural checks and offers build-and-upload directly for a connected repository. Existing files and connections are preserved.
<!-- /project-experience -->

## Open, edit, build

These steps describe **preview 0.15.4**. Stable 0.12.2 keeps its established skill interface. Use **Switch to Pre-Release Version** in VS Code Extensions for this redesigned project screen.

Open **SkillJetty: Open Workbench** in VS Code.

1. **Home:** choose an existing skill, **New skill**, or **New plugin**.
2. **Editor:** make your changes, then click **Build / Share**. Changes save automatically. Checks run for you; any errors link to the file that needs fixing.
3. **Build / Share:** review the name and included skills. With a repository connected, **Build & upload** creates the package and uploads it in one action. **Save locally** is alongside it. Without a repository, build on this computer.

The result shows the actual saved package and GitHub links. A plugin ZIP is created by the build action; installing it in Claude is separate. GitHub uploads open a pull request for review and are not merged automatically.

Your project and sharing destination stay visible. SkillJetty remembers the project you explicitly choose and manages its internal files. Existing connected projects continue where they are. No folder migration or rearrangement is required.

The header shows **Build space → Local repository ↔ Remote repository**. Build space holds editable work and packages; the local Git copy connects to the remote. **Sync repository** brings remote changes into the local copy safely. For a new managed project, the first upload prepares the missing default local repository automatically. You do not need another folder-selection or setup command. Uploads open a review branch and pull request; merging stays a separate decision.

[Plugin details](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) · [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting) · [Repository settings](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup)

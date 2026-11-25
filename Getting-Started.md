# Get started

> **Preview 0.15.8 is in release checks — November 25, 2026.** It adds **Open a skill or plugin file** for `.plugin`/plugin ZIP archives and **Export or upload this plugin** for the edited copy. To reuse a plugin version, choose **Replace this version on GitHub**, or **Replace this version** in a bundle build. Prior packages/receipts and Git history are preserved. Check [Release Channels](Release-Channels) for publication; the latest verified preview is currently 0.15.7.

> **Delivery status — November 9, 2026:** Stable **0.12.3** and preview **0.15.6** are published and publicly verified. Both include the guided repository connection repair.

## Choose where work happens

Open **SkillJetty: Open Workbench** in VS Code. Choose a workbench folder for SkillJetty's drafts, builds and recovery. You do not need a GitHub connection to create, open, edit or build a skill.

Your project summary names three locations: **Workbench folder**, **Local repository** and **Remote repository**. Paths are visible. The local Git repository is chosen separately from the workbench.

To share through GitHub, choose **Connect repository**, enter the repository address, then select an existing local Git copy or confirm **Create a local copy**. Review all three locations and connect. See the [short connection guide](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup). Connecting does not upload anything.

## Preview: open, edit, build

Preview 0.15.6 keeps the redesigned project experience:

1. **Home:** choose existing work, **New skill**, or **New plugin**.
2. **Editor:** make changes, then choose **Build / Share**. Checks run for you and link errors to the relevant file.
3. **Build / Share:** review the package. Use **Build & upload** with a connected repository, or save locally.

The selected build action creates the skill package or plugin ZIP. Installing a plugin into Claude, or submitting it to a directory, is separate. Preview's optional Gemini ZIP and compatibility report do not establish application runtime compatibility.

## Stable: create, edit, check, submit

Stable keeps its established skill workflow: create or open a skill, edit it, run the check, then save a package locally or submit through the connected repository. Version 0.12.3 repairs connection setup without promoting preview-only plugin/bundle features.

## Continue and sync

**Open skill from repository** opens a skill from your selected local copy. **Sync repository** downloads remote changes when requested. Account sign-in and switching stay available; do not paste credentials into GitHub addresses.

Changing connections preserves drafts, packages, previous local repositories and upload receipts. Review branches and PRs require their own review/merge; an upload does not silently rewrite your visible local checkout.

Save work before updating or reloading VS Code, then confirm the loaded version in SkillJetty. Public availability does not establish installation on every profile or computer.

[Where files live](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders) · [Plugin details](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) · [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting)

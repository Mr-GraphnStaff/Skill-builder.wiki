# SkillJetty by DAF-TECH

> **Preview update in progress — November 22, 2026.** Version 0.15.7 adds **Open a plugin folder** for editing, packaging for Claude, and GitHub review. Check [Release Channels](Release-Channels) for verified availability.

> **Known connection issue — November 9:** Preview 0.15.6 and stable 0.12.3 reject an existing local repository when its SkillJetty workbench is a child folder. A corrective fix is in progress; no correction is published yet. Preserve the existing repository, workbench and drafts. No folder move or cache deletion is required to investigate this issue.

> **Delivery status — November 9, 2026:** Stable **0.12.3** and preview **0.15.6** are published and publicly verified. Both include the guided repository connection repair.

## Three locations, one connection

- **Workbench folder:** SkillJetty's drafts, builds, temporary work and recovery files.
- **Local repository:** the Git copy on this computer containing your shared skills and ZIP files.
- **Remote repository:** the matching repository on GitHub.

The workbench and local Git repository are separate folders. Full paths and the remote destination are visible in your project summary.

Choose **Connect repository** or **Change connection**. Enter the GitHub repository, choose an existing local copy or **Create a local copy**, then review the exact folders and remote before connecting. This opens a connection flow, not generic Settings. Creating a local copy requires confirmation. Nothing is uploaded during setup.

**Sync repository** downloads remote changes when you request it. **Open skill from repository** lets you continue work from that copy. GitHub sign-in and account switching remain available; local editing and building need no GitHub account.

[Connect a repository](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) · [Get started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) · [Where files live](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders)

## Build locally or share

Preview retains its **Home → Editor → Build / Share** workflow, skill and Claude plugin exports, and optional Gemini ZIPs. Stable retains its established skill **Create/Open → Edit → Check → Submit** workflow. The connection repair does not promote preview's plugin/bundle features into stable.

Connecting a repository does not move drafts, pull an existing checkout, upload a package or merge a PR. Choose the build or share action separately. A saved package, GitHub upload, PR merge and installation in another application are separate results.

The earlier preview 0.15.5 merged-upload retry repair remains included. Its separate custom plugin-only release-notes limitation is retained in [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes); do not delete old ZIPs or receipts to retry.

[Release channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels) · [Release notes and verification limits](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) · [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting)

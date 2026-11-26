# SkillJetty by DAF-TECH

## November 26, 2026: plugin import preparation fix pending

Opening a plugin archive in pre-release 0.15.8 unpacks a complete editable copy, but immediately opens plugin.json and can hide the repository preparation action. If this happens, return to **Your project** in the SkillJetty workbench, then choose **Export or upload this plugin** and **Submit to GitHub for review**. Use the already imported copy.

A local 0.15.9 candidate keeps the unpacked plugin visible, shows its editable folder, and offers **Submit to GitHub for review** directly. It checks and packages the complete plugin before confirming the destination. **Edit plugin files** opens its folder and manifest explicitly. Candidate validation is in progress; 0.15.9 has not been published or installed for users. Existing archives and drafts are preserved.

> **Delivery verified — November 25, 2026.** Public pre-release **0.15.8** opens third-party `.plugin`/plugin ZIP archives and supports explicit plugin-version replacement. The public package exactly matches the reviewed artifact. Stable remains **0.12.3**. [Release Channels](Release-Channels) records catalog and switching verification.


## Three locations, one connection

- **Workbench folder:** SkillJetty's drafts, builds, temporary work and recovery files.
- **Local repository:** the Git copy on this computer containing your shared skills and ZIP files.
- **Remote repository:** the matching repository on GitHub.

The workbench and local Git repository have distinct roots. Preview 0.15.7 can connect an existing repository that contains a private workbench after checking that Git excludes its files. Full paths and the remote destination are visible in your project summary.

Choose **Connect repository** or **Change connection**. Enter the GitHub repository, choose an existing local copy or **Create a local copy**, then review the exact folders and remote before connecting. This opens a connection flow, not generic Settings. Creating a local copy requires confirmation. Nothing is uploaded during setup.

**Sync repository** downloads remote changes when you request it. **Open skill from repository** lets you continue work from that copy. GitHub sign-in and account switching remain available; local editing and building need no GitHub account.

[Connect a repository](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) · [Get started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) · [Where files live](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders)

## Build locally or share

Preview retains its **Home → Editor → Build / Share** workflow, skill and Claude plugin exports, and optional Gemini ZIPs. Stable retains its established skill **Create/Open → Edit → Check → Submit** workflow. The connection repair does not promote preview's plugin/bundle features into stable.

Connecting a repository does not move drafts, pull an existing checkout, upload a package or merge a PR. Choose the build or share action separately. A saved package, GitHub upload, PR merge and installation in another application are separate results.

The earlier preview 0.15.5 merged-upload retry repair remains included. Its separate custom plugin-only release-notes limitation is retained in [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes); do not delete old ZIPs or receipts to retry.

[Release channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels) · [Release notes and verification limits](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) · [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting)

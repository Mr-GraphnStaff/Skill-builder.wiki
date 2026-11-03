# Connect and sync your repository

<!-- project-experience -->
## Project experience — November 3, 2026

Preview **0.15.4 is published and verified**. Stable remains **0.12.2**. See [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) for verification and its limits.

Home shows your work automatically. Required choices and next actions are visible. Build / Share runs the structural checks and offers build-and-upload directly for a connected repository. Existing files and connections are preserved.
<!-- /project-experience -->

If your repository is already connected, keep using it. Its name appears under **Local repository**, and its destination appears under **Remote repository**.

To connect or change the destination, choose **Connect repository** or **Change connection**. Enter the GitHub repository address in SkillJetty's native VS Code settings, for example `https://github.com/your-org/skills`. Use the repository address, not an individual skill, file or `tree/` page. An existing local repository setting identifies its Git root containing `.git`.

For a new managed project, leave the local repository override unset. SkillJetty prepares its one default local Git copy on first upload, or when you choose **Sync repository**. You do not need to create its internal folders. Existing accepted repository setups keep their current mapping; unrelated folders are not adopted or moved.

**Sync repository** brings remote changes into that local copy. It stops on conflicting local work, a different repository identity, or an unexpected folder appearing during setup. Preserve those files and read the visible error before retrying.

**Build & upload** prepares the packages and sends a review branch to the connected remote. Review and merge are separate. **Save locally instead** builds without uploading. Editing settings alone does not run Sync or upload anything.

VS Code asks for GitHub sign-in when an online action needs it. **SkillJetty: Connect GitHub Account** changes the account. Local editing and building work without sign-in. The gear remains available for all native settings.

[Get started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) · [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting)

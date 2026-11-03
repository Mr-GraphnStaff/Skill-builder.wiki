# Getting started: your work folder is not your sharing repository

<!-- simple-skill-plugin-flow -->
## Clearer skill and plugin workflow — November 3, 2026

**Preview 0.15.3 is being repaired and verified; it is not yet public. The verified public preview remains 0.15.2, and stable remains 0.12.2.**

The current instructions made plugin creation hard to discover: its choice appeared only at Submit, and optional Git settings dominated Start. A fresh local workbench could also inherit repository settings belonging to another folder. The repair puts Skill versus Plugin at Start, carries the choice through the steps, and keeps GitHub setup separate from local saving. Plugin exports from accepted existing repositories are also being repaired. No repository, draft or workbench is being adopted, moved or connected automatically.
<!-- /simple-skill-plugin-flow -->

<!-- existing-repository-recovery -->
## Existing repository recovery — November 3, 2026

**Public pre-release 0.15.2 is published and verified. Stable remains 0.12.2.** The public catalog flags and downloaded extension payload were checked against the reviewed build. This does not establish the version loaded on every user computer.

Preview 0.15.0 could reject an existing saved repository setup and remain on “Waiting” after folder selection. The repair restores the ordinary Create/Open → Edit → Check → Submit workflow for explicitly configured, previously connected repositories. Managed-workbench setup remains optional; existing repositories and drafts are not moved or converted.

Use the Git repository root containing `.git` as the local repository and its root GitHub address as the remote. A skill/version folder and a GitHub `tree/` or `blob/` page are not repository settings. Do not add setup markers or move existing skills to bypass the error. See [the recovery troubleshooting guidance](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting#existing-repository-missing-or-workbench-selection-waits).

A running build, installed profile entry, and public channel are separate states. Stay in the profile you intend to use and check its installed version; a later gallery install can replace a local test package.
<!-- /existing-repository-recovery -->

<!-- pre-release-0.15-status -->
## Earlier preview 0.15.0 delivery — November 3, 2026

**Earlier public pre-release 0.15.0 was published and verified.** See Release Notes for the exact build and verification evidence. Production remains on its separately verified release; check your installed version in VS Code.

[Plugin exports and archiving](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) explains the new workflow and its limits. Earlier dated release evidence below is retained as history.
<!-- /pre-release-0.15-status -->

Stable **0.12.2** and preview **0.13.2** are branding-only follow-ups to 0.12.1 and 0.13.1. Their runtime and folder behavior are unchanged. Below, the stable four-field setup applies to 0.12.2, and the preview gear setup introduced in 0.13.1 applies to 0.13.2.

**Choose your version first.** Current preview **0.13.1** puts both repository choices into VS Code Extension Settings and shows a read-only workbench summary. Follow its [gear-based setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup#preview-0131-configure-once-with-the-gear) and [explicit Palette actions](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Command-Palette-Walkthrough#preview-0131-native-commands). Stable **0.12.1** and older preview **0.13.0** use the four fields plus workbench setup below. The folder layout and local editing/package steps remain the same; no existing work is moved. Publication does not prove this version is installed on your computer.

Install **SkillJetty by DAF-TECH** from the [official Marketplace listing](https://marketplace.visualstudio.com/items?itemName=DavidFarris.skill-builder). Check [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels) before selecting the public preview.

Begin with **Extensions → SkillJetty's gear → Extension Settings**. The [four-field settings walkthrough](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup#open-the-same-four-field-settings-screen) shows exactly what to enter or leave empty in **Claude Code Skills Directory**, **Dist Directory**, **Project Root** and **Skills Directory**, and explains User versus Workspace settings. The field prefix **Skill Builder:** belongs to SkillJetty's existing setting names.

If you prefer keyboard navigation, the [optional Ctrl+Shift+P walkthrough](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Command-Palette-Walkthrough) gives exact Command Palette entries and the workbench buttons that follow. No terminal commands are needed for these walkthroughs.

## Make these two choices separately

Use these fictional sibling folders, or your own equivalents:

```text
C:/AI-Work/
├── SkillJetty-Work/       Editable drafts, local versions and recovery
└── Skills-Repository/    Local Git copy used to share through GitHub
```

Open **SkillJetty-Work** in VS Code. Stable uses it directly when `skillBuilder.projectRoot` is empty. Preview uses its `.skilljetty-prerelease` child. Later, in repository settings, select **Skills-Repository** as **Local project**. Selecting that sharing repository does not move your drafts into it.

For this starting example, leave the settings screen's **Project Root** and **Claude Code Skills Directory** boxes empty, leave **Skills Directory** as `skills` and **Dist Directory** as `dist`, then select the Git repository through the workbench. If VS Code is open on a different folder, set Project Root to the intended work folder; do not put the sharing repository there just to connect GitHub.

The work folder does not have to be a Git repository. The sharing repository does need Git metadata and a matching remote. Keeping them separate avoids ordinary draft edits interfering with repository pulls. [Concepts and Folders](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders) defines the terminology; [Repository Layout](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Repository-Layout) shows exactly where each file belongs.

## Make a local skill

1. Press **Ctrl+Shift+P**, run **File: Open Folder…**, and choose the work folder. Then press **Ctrl+Shift+P** again and run **SkillJetty: Open Workbench**. (On macOS, use Cmd+Shift+P.)
2. Create a skill or open an existing `.skill` package or skill folder. Use **Load skills** to show saved work when needed.
3. Edit `SKILL.md` and any supporting text files. Existing nested folders and binary files are preserved; binary files are not editable as text.
4. Run the **Sanity check**. It checks the skill's structure and file identity. It does not run an AI model, prove compatibility with an application, or replace a security scanner.
5. Choose **Continue to submission**, then review the sharing summary and version notes. Choose **Save package on this computer** to keep the result local.

Repository setup is optional for local creation, editing and packaging. Your extension version and your skill's version are separate numbers.

## Share through GitHub

1. Open **Repository & GitHub settings**, fill in **Repository address (required)** and choose **Connect repository**. Confirm **Registered remote** shows the intended destination.
2. Choose **Choose local project folder…**, then select the actual local Git root, for example `C:/AI-Work/Skills-Repository`. It contains its own `.git` directory; do not select `.git` itself. An empty destination can be initialized by **Git pull**. A nonempty non-Git folder is preserved.
3. Use **Verify local and remote** to inspect state without downloading changes. Use **Git pull** to update the local repository when appropriate. These are workbench buttons, not separate SkillJetty Command Palette commands.
4. Use **Connect GitHub account** when needed for the VS Code-managed PR session. Git upload access and this API session must both work; choosing an account does not prove every access path works.
5. Review the draft's file summary and version notes, then choose **Upload & create PR**. An optional reviewer request sends a notification to that reviewer.
6. Read the receipt. An upload creates or updates a review branch; a PR is a separate recorded result.
7. Review the PR. Approval alone does not merge it. Use **Merge PR and delete branch** only when that exact submission is ready and your repository rules permit it.

The repository stores a folder for each skill/version containing its `.skill` package, source snapshot, version notes and integrity manifest. Imported original package bytes are also preserved where applicable. Replacing a chosen version keeps recovery/history rather than silently discarding the earlier contents.

For an already published example version, **Open skill from project…** should select `Skills-Repository/meeting-notes/1.0.0/source/meeting-notes`, the folder containing `SKILL.md` directly. Do not select the repository root or the `1.0.0` bundle folder. The [layout diagrams](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Repository-Layout) show the difference.

See [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) before changing a directory setting: the legacy `skillsDirectory` and `distDirectory` settings do not relocate the current guided draft and release folders.

## Follow progress and recover work

**Activity** shows the current workflow's real steps and the next action. A new skill workflow starts a new list. Canceled or failed opening attempts retain useful prior context.

If upload succeeds but PR creation fails, use **Check PRs** and the saved receipt before attempting another upload. Saved drafts and recoverable versions are retained when a step cannot finish. See [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting) for recovery guidance.

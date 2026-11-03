# Concepts and folders: what goes where?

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

<!-- existing-repository-recovery -->
## Existing repository recovery — November 3, 2026

**Earlier preview 0.15.2 was published and verified. Stable remains 0.12.2.** The public catalog flags and downloaded extension payload were checked against the reviewed build. This does not establish the version loaded on every user computer.

Preview 0.15.0 could reject an existing saved repository setup and remain on “Waiting” after folder selection. The repair restores the ordinary Create/Open → Edit → Check → Submit workflow for explicitly configured, previously connected repositories. Managed-workbench setup remains optional; existing repositories and drafts are not moved or converted.

Use the Git repository root containing `.git` as the local repository and its root GitHub address as the remote. A skill/version folder and a GitHub `tree/` or `blob/` page are not repository settings. Do not add setup markers or move existing skills to bypass the error. See [the recovery troubleshooting guidance](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting#existing-repository-missing-or-workbench-selection-waits).

A running build, installed profile entry, and public channel are separate states. Stay in the profile you intend to use and check its installed version; a later gallery install can replace a local test package.
<!-- /existing-repository-recovery -->

<!-- pre-release-0.15-status -->
## Earlier preview 0.15.0 delivery — November 3, 2026

**Earlier public pre-release 0.15.0 was published and verified.** See Release Notes for the exact build and verification evidence. Production remains on its separately verified release; check your installed version in VS Code.

[Plugin exports and archiving](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) explains the new workflow and its limits. Earlier dated release evidence below is retained as history.
<!-- /pre-release-0.15-status -->

Version note: stable **0.12.2** and preview **0.13.2** preserve the folder relationships below; they are branding-only follow-ups to 0.12.1 and 0.13.1.

The folder relationships below stay the same in preview 0.13.1. Its repository choices move from workbench forms into Extension Settings; stable 0.12.1 and older preview 0.13.0 retain the older controls. Use the [version-specific setup guide](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) for the correct screen.

SkillJetty has two different jobs: **help you edit a skill on your computer**, and **help you submit a saved version to a repository for review**. The folders for those jobs do not have to be the same folder.

The examples below are fictional. You can choose different names and locations. Use them to understand the relationships, not as folders that must already exist.

## Start with this example

```text
C:/AI-Work/
├── SkillJetty-Work/       Your editable work, local packages and recovery records
├── Skills-Repository/    The local Git copy of the repository you share through
└── Original-Skills/      Optional original folders/packages you import

GitHub: https://github.com/example/skills.git
        The online repository connected to Skills-Repository
```

**You choose the work folder and the sharing repository separately.** Choosing `Skills-Repository` in repository settings does not move your drafts out of `SkillJetty-Work`. Changing the work folder does not automatically reconnect the sharing repository used by the old work folder.

We recommend separate sibling folders, as above, because editing a draft then does not make the sharing repository dirty. This is a practical arrangement, not a requirement that every user must always use two separate folders. The implications of combining them are explained in [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup).

![Diagram: originals are copied into work data, while local Git data supports an isolated submission to GitHub.](https://raw.githubusercontent.com/wiki/Mr-GraphnStaff/Skill-builder/images/work-and-sharing.png)

<details>
<summary>Alternative Mermaid version</summary>

```mermaid
flowchart LR
    O["Original skill folder or package"] -->|"Open: copy into an editable draft"| W["SkillJetty work folder"]
    W -->|"Save package: stays on this computer"| P["Saved local version"]
    P -->|"Upload and create PR"| S["Temporary isolated submission copy"]
    L["Local Git Skills repository"] -->|"Reuse downloaded Git data"| S
    R["GitHub repository"] -->|"Fetch current destination information"| S
    S -->|"Push a review branch"| R
    R -->|"Explicit Git pull"| L
```

</details>

**Text alternative:** opening copies the original into your work folder. Saving creates a local version there. Uploading prepares a separate temporary submission copy, reuses Git data from the selected local repository when configured, fetches current remote information, and pushes the review branch. The separate **Git pull** action updates the selected local repository. Uploading is not the same action as pulling that local repository.

## The terms, in everyday language

| Term | Meaning in this guide | Example |
|---|---|---|
| **VS Code workspace** | The folder, or group of folders, opened in VS Code. It gives the extension a starting location and a place for project-specific settings. | Open `C:/AI-Work/SkillJetty-Work` in VS Code. |
| **Work folder** | The folder SkillJetty uses for its own editable drafts, saved releases and recovery records. It can be the opened folder or a separately chosen folder. | `C:/AI-Work/SkillJetty-Work` in stable. |
| **Draft** | The editable copy you are currently improving. A draft is not an uploaded release. | `skills/meeting-notes/SKILL.md` inside the work folder. |
| **Skill** | Instructions plus optional supporting files intended for an AI application. `SKILL.md` is the skill's main file. | A `meeting-notes` folder containing `SKILL.md`, references and assets. |
| **Source** | The unpacked files that make up a skill. “Source” here can include Markdown, images or other assets, not just program code. | `SKILL.md` and `references/format.md`. |
| **Package** | One `.skill` archive containing the skill files, suitable for saving or transferring as one file. | `meeting-notes-1.0.0.skill`. |
| **Release / version** | A saved snapshot with a version number, package, source copy, version notes and integrity information. | Skill version `1.0.0`. This is different from extension version `0.12.1`. |
| **Git** | The program that records file snapshots and their history. It runs locally; GitHub is a separate service. | Git records the files in `Skills-Repository`. |
| **Local repository** | A Git repository on your computer, including its files and its own `.git` directory. | `C:/AI-Work/Skills-Repository`. |
| **Repository root** | The top folder of that local Git repository. It contains `.git`; it is not the `.git` folder itself. | Select `Skills-Repository`, not `Skills-Repository/.git`. |
| **Remote repository** | The repository reached over a network, usually on GitHub for the guided PR workflow. | `https://github.com/example/skills.git`. |
| **origin** | Git's usual saved name for the remote address. SkillJetty checks that this address matches the repository registered in the workbench. | `origin` points to the example GitHub URL. |
| **Commit** | A recorded Git snapshot, identified by a hash. A commit identifies the exact revision being submitted or reviewed. | A PR refers to the uploaded commit, not just a folder name. |
| **Branch** | A named line of commits. SkillJetty uploads to a review branch so the submission can be considered before it changes the default branch. | A submission branch such as `skills/meeting-notes/1.0.0`. |
| **Default branch** | The repository's normal starting branch. GitHub repositories commonly use `main`, but the name can differ. SkillJetty detects it. | `main` is an example, not a required value to type. |
| **Pull** | Download incoming commits and update the local repository when it can be advanced safely. | **Git pull** updates `Skills-Repository`. |
| **PR / pull request** | A GitHub request to review and merge changes from the uploaded branch into the default branch. Opening a PR does not merge it. | **Upload & create PR** prepares a submission for review. |
| **Merge** | Accepting the submitted changes into the target branch. Approval and merge are separate outcomes. | **Merge PR and delete branch**, when you choose it and repository rules permit it. |
| **Dirty repository** | A local repository whose working files differ from the recorded state, or that has additional files the safety check needs you to resolve. | An edited tracked file, or an ignored non-control draft folder. |

## Three choices that are easy to confuse

### 1. “Which folder does SkillJetty use for my work?”

This is the **work folder**. The **Choose workspace folder** action and `skillBuilder.projectRoot` relate to this choice. It contains local drafts and saved release snapshots. It does not need to be a Git repository.

### 2. “Which repository will receive my submission?”

This is the **registered remote**. You connect its address in **Repository & GitHub settings**. Connecting detects the remote's default branch. It does not upload your skill or move files.

### 3. “Where is that repository's local Git copy?”

This is **Local project**, selected with **Choose local project folder…** or **Change local folder…**. It must be the actual local Git root with its own `.git` directory, or an empty destination that **Git pull** can initialize by cloning the registered remote. This selection is separate from the work folder and from the four VS Code settings.

## What happens to my original files?

Opening an external skill folder copies its files into the managed draft area. Opening an external `.skill` package creates an editable draft and preserves the imported archive bytes. The original external input is not moved into the work folder or edited in place by that import.

After a successful submission, an unchanged **managed draft** can leave the active list and be archived recoverably. Newer unsent edits are retained. If you deliberately open the exact managed draft folder already under the work folder's `skills` directory, that is the managed copy itself, not a separate external original.

See [Repository Layout](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Repository-Layout) to locate each copy, and [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) for a complete setup walkthrough.

# Set up SkillJetty inside VS Code with Ctrl+Shift+P

Version note: **preview 0.13.2** has the same eight commands as 0.13.1 below. **Stable 0.12.2** keeps the older stable setup described for 0.12.1. The branding-only updates do not change command titles or behavior.

**Version matters:** the native commands below belong to **preview 0.13.1**. Stable **0.12.1** and older preview **0.13.0** use the older workbench repository controls in sections D–F later on this page. The gear → Extension Settings remains the recommended configuration route; the Command Palette runs explicit actions.

## Preview 0.13.1: native commands

Press **Ctrl+Shift+P** (macOS **Cmd+Shift+P**) and type the exact title:

| Command | What happens |
|---|---|
| **SkillJetty: Open Workbench** | Opens or reveals the editing workbench. An active draft stays attached to its original work folder. |
| **SkillJetty: Open Settings** | Opens SkillJetty's VS Code Extension Settings. Set the work folder, preview repository URL and local repository path here. |
| **SkillJetty: Connect GitHub Account** | Runs the explicit VS Code-managed GitHub sign-in/account action. No token belongs in a setting. |
| **SkillJetty: Verify Skills Repository** | Resolves and validates the desired repository/local-folder tuple, then reads its state. It does not pull working files. |
| **SkillJetty: Pull Skills Repository** | Explicitly clones into an empty selected local folder or fetches and fast-forwards its existing matching repository when safe. |
| **SkillJetty: Open Skill from Repository** | Opens the folder picker at the selected local repository so you can choose the actual skill source folder containing `SKILL.md`. |
| **SkillJetty: Create GitHub Repository** | Offers an explicit creation/confirmation action. Creating a repository does not silently replace your configured sharing destination; put its resulting URL in Settings if you want to use it. |
| **SkillJetty (Pre-release): Show Performance Log** | Opens the local performance log. This does not upload or change settings. |

### Worked example without terminal commands

1. Run VS Code's **File: Open Folder…** and choose `C:/AI-Work/SkillJetty-Work`. The dialog's **New folder** control can create it.
2. Run **SkillJetty: Open Settings**, choose **Workspace**, leave Project Root blank, and enter your real repository URL plus `C:/AI-Work/Skills-Repository` as the local path. See the [six-setting walkthrough](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup#preview-0131-configure-once-with-the-gear). These are fictional example folders.
3. Run **SkillJetty: Open Workbench** and check the read-only setup summary. Saving settings has not cloned, pulled, signed in or uploaded anything.
4. Run **SkillJetty: Connect GitHub Account** if needed, then **SkillJetty: Verify Skills Repository** for an existing checkout or **SkillJetty: Pull Skills Repository** for an empty clone destination. Git upload credentials and VS Code's API session can differ.
5. Run **SkillJetty: Open Skill from Repository**. In the versioned example below, select `Skills-Repository/meeting-notes/1.0.0/source/meeting-notes`, whose immediate child is `SKILL.md`. Do not choose the repository root as the skill source.
6. Edit the imported draft, run Sanity check, then review a fresh submission summary. Use **Save package on this computer** or **Upload & create PR** in the workbench; there is no new upload Palette command.

An empty local path permits upload's temporary checkout route but is insufficient for Verify/Pull/Open Skill from Repository. Changing Project Root with an active draft requires saving, closing and reopening the workbench; it does not move the draft.

## Published stable 0.12.1 and preview 0.13.0 walkthrough

Use **Ctrl+Shift+P** on Windows/Linux to open VS Code's **Command Palette**: the searchable list of editor commands. On macOS, use **Cmd+Shift+P**. These are VS Code UI steps, not terminal commands.

The central distinction throughout this walkthrough is:

- **Work folder:** `C:/AI-Work/SkillJetty-Work` — where SkillJetty keeps your editable drafts and local versions.
- **Local repository:** `C:/AI-Work/Skills-Repository` — the separate Git copy used for sharing with GitHub.

These fictional names are examples, not existing folders on your computer. Use your own equivalents. The [concept guide](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders) explains Git, remote, branch and PR before you need them.

## A. Open the work folder

1. In VS Code, press **Ctrl+Shift+P**.
2. Type **File: Open Folder** and select **File: Open Folder…** from the matching results. Alternatively use VS Code's **File → Open Folder…** menu.
3. In the folder dialog, select `C:/AI-Work/SkillJetty-Work` and confirm the selection. Use the dialog's **New folder** control to create the ordinary example folders if necessary; no terminal command is needed.
4. The VS Code Explorer should now show this work folder. You have not selected the local sharing repository yet, and you have not uploaded anything.

If you already use a multi-folder workspace, remember that SkillJetty uses its first workspace folder as the default starting root. A single work folder is easier for this first setup.

## B. Check the work-folder setting

1. Press **Ctrl+Shift+P** again.
2. Type **Preferences: Open Workspace Settings (JSON)** and select that exact command.
3. If your intended work folder is already the folder you opened in step A, the recommended `projectRoot` value is empty:

```json
{
  "skillBuilder.projectRoot": ""
}
```

This means **use the opened work folder**. If your settings file already contains other settings, add or edit this property inside its existing JSON object; do not replace unrelated settings.

If you deliberately want to use a different work folder from the one opened in VS Code, this is the explicit-path alternative:

```json
{
  "skillBuilder.projectRoot": "C:/AI-Work/SkillJetty-Work"
}
```

Use one example, not two duplicate `projectRoot` keys. Save the file. Forward slashes work in these Windows examples; a backslash in JSON must be doubled.

This setting selects the **work folder**, not the Git repository. Do not put your GitHub URL or `C:/AI-Work/Skills-Repository` here merely because you want to share through it. The [settings reference](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) explains all four declared settings and their legacy-workflow limits.

For stable, the effective work folder is the chosen folder itself. Preview keeps work under its `.skilljetty-prerelease` child instead. Neither choice moves existing drafts between channels.

## C. Open the SkillJetty workbench

1. Press **Ctrl+Shift+P**.
2. Type **SkillJetty: Open Workbench**.
3. Select it and press Enter.
4. The workbench opens inside VS Code. If it asks **Choose where your work belongs**, choose **Choose workspace folder**, then select your work folder. This is still the work-folder decision, not the local-repository decision.

At Start you can use **Create a new skill**, **Open a .skill file**, or **Open a skill folder** without connecting GitHub. **Load skills** displays saved work when you ask for it.

If the command is absent, check that SkillJetty is installed/enabled in this VS Code profile and that you are searching the Command Palette. **Ctrl+P** alone is VS Code's file-opening search, not the Command Palette used in this walkthrough.

## D. Connect the GitHub destination using workbench buttons

The following are **buttons inside SkillJetty**, not additional Command Palette commands.

1. Open **Repository & GitHub settings** in the workbench.
2. In **Repository address (required)**, enter your real repository address. The fictional example is `https://github.com/example/skills.git`.
3. Choose **Connect repository**. The repository needs an initial commit so its default branch can be detected. Do not enter a branch name merely because an example uses `main`.
4. Confirm that **Registered remote** shows the intended repository.

**Find my repositories** is an optional alternative to entering a known address and uses the signed-in GitHub CLI account. **Connect GitHub account** handles the VS Code-managed GitHub session used for PR actions. Git upload credentials, the CLI account and the VS Code API session can differ; selecting one does not prove the others have access.

Connecting the destination does not copy or upload your draft.

## E. Choose the local Git root, then Verify or Pull

1. In the same settings section, choose **Choose local project folder…**.
2. Select `C:/AI-Work/Skills-Repository` — the top folder containing its own `.git` directory if it already exists. Do not select `.git`, a skill/version subfolder or the work folder just because it contains your draft.
3. Confirm that **Local project** shows the intended location. This does not move your drafts.
4. Choose **Verify local and remote** to read its state. Verification does not download changes.
5. Use **Git pull** when you want to download incoming changes. If the selected destination is empty, this action creates its first clone; a nonempty non-Git folder is preserved and rejected. Existing local changes or ignored non-control files can require attention first.

The first successful pull gives the local folder its own `.git` directory and repository files. Later pulls update that local copy when it can advance safely. They do not import a skill into the draft list or create a PR.

## F. Open one skill from a versioned repository

Suppose the local repository contains the following published version:

```text
C:/AI-Work/Skills-Repository/
└── meeting-notes/
    └── 1.0.0/
        ├── source/
        │   └── meeting-notes/
        │       └── SKILL.md
        ├── meeting-notes-1.0.0.skill
        ├── CHANGELOG.md
        └── release.json
```

1. Choose **Open skill from project…** in SkillJetty.
2. In the folder dialog, navigate to `C:/AI-Work/Skills-Repository/meeting-notes/1.0.0/source/meeting-notes`.
3. Select that final **meeting-notes** folder: it contains `SKILL.md` directly inside it.
4. SkillJetty copies it into an editable draft under the effective work folder's `skills/meeting-notes`. The versioned source in the sharing repository remains the original input to this import.

Do not choose `Skills-Repository` or `meeting-notes/1.0.0` as the skill source folder; neither has the skill's `SKILL.md` directly inside it in this layout. You can instead open `meeting-notes-1.0.0.skill` using **Open a .skill file**.

## G. Check, save or submit

1. Edit the managed draft in the workbench.
2. Choose **Sanity check**. Read the structural findings; this is not a model run or a security/compatibility certification.
3. When the check allows it, choose **Continue to submission**.
4. Review the file comparison, release number and notes.
5. Choose **Save package on this computer** to keep the version local, or **Upload & create PR** for a connected GitHub repository. An optional reviewer request notifies that person.
6. Read the receipt before retrying anything. Upload, PR creation, review, merge and branch cleanup are separate outcomes.

For a successful local save, the bundle is under the work folder's `releases/meeting-notes/<version>` directory. **Show package in folder** opens its saved location. For a submission, use the recorded PR link and review before choosing the explicit merge action.

## H. Open the performance log from the palette

Press **Ctrl+Shift+P**, then select:

- Stable: **SkillJetty: Show Performance Log**.
- Preview: **SkillJetty (Pre-release): Show Performance Log**.

This opens the local output log. It does not publish, upload a package, or change repository settings. Stable deliberately hides the workbench log button while retaining this palette command. Review any information before sharing it with support.

These and **SkillJetty: Open Workbench** are the public entries in stable 0.12.1 and older preview 0.13.0. Preview 0.13.1 adds the native commands listed at the top of this page. **Upload & create PR** remains a reviewed workbench action rather than a Palette command.

## Optional: open an existing draft file directly

Once the work folder is open and the draft exists, **Ctrl+P** can find a file such as `skills/meeting-notes/SKILL.md`. In preview, the corresponding relative path from the base work folder is `.skilljetty-prerelease/skills/meeting-notes/SKILL.md`. A `.vscode/settings.json` file appears in file search only if it actually exists; use the workspace-settings command above to open the appropriate settings editor instead of guessing its location.

For the underlying VS Code controls, see Microsoft's [Command Palette/user-interface guide](https://code.visualstudio.com/docs/editing/getting-started/userinterface) and [workspace-settings guide](https://code.visualstudio.com/docs/configure/settings).

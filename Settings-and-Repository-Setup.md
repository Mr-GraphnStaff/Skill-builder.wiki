# Settings and repository setup

Applies to published stable **0.12.1** and public preview **0.13.0**.

Start with the **four fields shown by the extension's gear → Extension Settings**. This page explains what to leave in each box, where the paths lead, and the separate repository choices that come afterward. Read [Concepts and Folders](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Concepts-and-Folders) if Git, remote, branch or PR are unfamiliar terms.

## Open the same four-field settings screen

1. In VS Code, open **Extensions** from the left activity bar (Ctrl+Shift+X on Windows/Linux).
2. Find the installed **SkillJetty — Agent Skills Studio** extension.
3. Open its **gear** menu and choose **Extension Settings**.
4. Select **Workspace** in the Settings editor when you want choices for this particular project. The **User** tab shows your user/profile-level settings; those can be inherited by other workspaces. A workspace override can differ from what you saw on the User tab, so check both before concluding which value is effective.

The settings group is SkillJetty, but the field labels still begin **Skill Builder:** because the extension retains its existing `skillBuilder.*` setting keys for compatibility. These are SkillJetty's settings, not evidence that you installed a different extension.

The following is a generic illustration of that screen, not a screenshot of anyone's computer:

```text
SkillJetty — Extension Settings

    User          Workspace       [select Workspace for this project]

    Skill Builder: Claude Code Skills Directory
    [                                                     ]   Leave empty

    Skill Builder: Dist Directory
    [ dist                                                ]   Leave dist

    Skill Builder: Project Root
    [                                                     ]   Empty if the work folder is open

    Skill Builder: Skills Directory
    [ skills                                              ]   Leave skills
```

In these **UI text boxes**, enter the value without surrounding JSON quotes. “Empty” means leave the box blank; do not type two quote characters. The quoted examples later in this page are for the JSON settings editor, which has different syntax.

### What should I put in each box?

For the recommended example, first open `C:/AI-Work/SkillJetty-Work` as the VS Code folder. Then:

| Exact label on the settings screen | Recommended starting value | What that means for you |
|---|---|---|
| **Skill Builder: Claude Code Skills Directory** | Leave the box empty | A destination used by the older Claude Code sync integration. The current guided create/check/package/PR flow does not need you to set it. This is not your sharing repository. |
| **Skill Builder: Dist Directory** | `dist` | Leave the older ZIP-export location at its default. Changing this does not move guided `.skill` releases; those go under the effective work folder's `releases` directory. |
| **Skill Builder: Project Root** | Leave the box empty **if you opened the intended work folder** | The setting that chooses where guided SkillJetty work belongs. Empty uses the opened workspace's first folder. To deliberately select another work folder, enter its real path here, for example `C:/AI-Work/SkillJetty-Work`. |
| **Skill Builder: Skills Directory** | `skills` | Leave older skill-discovery integration at its default. Guided editable drafts use the effective work folder's `skills` directory even if this legacy setting is changed. |

**None of these four boxes selects the local Git sharing repository.** Choose that separately inside SkillJetty's **Repository & GitHub settings → Choose local project folder…**. Likewise, none of the four boxes is for a GitHub URL. The URL belongs in the workbench's **Repository address (required)** field.

### Project Root: where an empty or filled box leads

All paths below are fictional examples. “Effective work folder” means the location actually used to hold the drafts and local releases.

| Folder opened in VS Code | Project Root box | Stable effective work folder | Preview effective work folder |
|---|---|---|---|
| `C:/AI-Work/SkillJetty-Work` | Empty | `C:/AI-Work/SkillJetty-Work` | `C:/AI-Work/SkillJetty-Work/.skilljetty-prerelease` |
| `C:/AI-Work` | `SkillJetty-Work` | `C:/AI-Work/SkillJetty-Work` | `C:/AI-Work/SkillJetty-Work/.skilljetty-prerelease` |
| Another ordinary folder | `C:/AI-Work/SkillJetty-Work` | `C:/AI-Work/SkillJetty-Work` | `C:/AI-Work/SkillJetty-Work/.skilljetty-prerelease` |

The second row uses a **relative path**: resolve it from the folder opened in VS Code. The third uses an **absolute path**: it already identifies the destination completely. A filled Project Root box selects work data in that location; it does not move old data there.

![Diagram: an empty or filled Project Root chooses work data; local Git repository selection is separate.](https://raw.githubusercontent.com/wiki/Mr-GraphnStaff/Skill-builder/images/project-root.png)

<details>
<summary>Alternative Mermaid version</summary>

```mermaid
flowchart LR
    S["Project Root box empty"] --> O["Use the first opened VS Code folder"]
    F["Project Root box contains a path"] --> C["Use that chosen work-folder path"]
    O --> B["Stable: chosen folder itself"]
    C --> B
    O --> P["Preview: .skilljetty-prerelease child"]
    C --> P
    R["Local Git repository selection"] --> W["Separate workbench repository settings"]
```

</details>

**Text alternative:** Project Root controls the editing-work location. Empty starts with the first opened folder; a filled path chooses another work location. Stable uses that folder, while preview isolates its work below it. The local Git sharing repository is a separate workbench choice.

### User, Workspace and Folder settings

Use **Workspace** for this project's paths so a change does not unexpectedly apply to other workspaces through your User settings. Showing default-looking values on the User tab does not prove there is no Workspace override. Stable and preview use the same setting keys, so do not assume User-level paths are channel-specific.

If a multi-folder workspace shows a **Folder** settings tab, choosing that tab or activating an editor does not select a different SkillJetty work root. SkillJetty starts from the first workspace folder. For a first setup, open one work folder; for an established multi-folder setup, use an explicit Workspace-level Project Root and verify the workbench's selected location.

For an optional keyboard route to the same workspace settings editor, see [the Ctrl+Shift+P walkthrough](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Command-Palette-Walkthrough). The rest of this page explains the separate sharing setup and the detailed setting rules.

## Recommended example: keep editing separate from sharing

Choose these fictional locations, or your own equivalents:

| Choice | Example | Who supplies it? |
|---|---|---|
| SkillJetty work folder | `C:/AI-Work/SkillJetty-Work` | You choose it; SkillJetty creates its working data inside. |
| Local sharing repository | `C:/AI-Work/Skills-Repository` | You choose an existing matching Git root, or an empty clone destination. |
| Registered remote | `https://github.com/example/skills.git` | You connect the actual GitHub repository you own or can contribute to. This URL is only an example. |

![Diagram: editing settings select work data, while repository settings select the local Git root and remote sharing destination.](https://raw.githubusercontent.com/wiki/Mr-GraphnStaff/Skill-builder/images/settings-and-sharing.png)

<details>
<summary>Alternative Mermaid version</summary>

```mermaid
flowchart TB
    V["Folder opened in VS Code"] -->|"projectRoot empty: use opened folder"| W["Effective stable work folder"]
    C["projectRoot set: use that chosen folder"] --> W
    W --> D["Editable drafts and saved local versions"]
    W --> I["Private workbench records"]
    R["Registered remote GitHub address"] --- L["Chosen local Git repository root"]
    D --> U["Upload and create PR"]
    L -->|"Reuse Git data; do not edit this checkout"| U
    U -->|"Fetch and submit the reviewed version"| R
```

</details>

**Text alternative:** the opened VS Code folder and optional `projectRoot` determine where SkillJetty stores editing work. Repository settings separately pair a GitHub address with a local Git root. Upload connects the saved version to that sharing destination; choosing a repository does not relocate the editable draft.

## Step 1: choose the work folder

For stable, opening `C:/AI-Work/SkillJetty-Work` in VS Code and leaving `skillBuilder.projectRoot` empty uses that folder directly. If SkillJetty has no work folder, its **Choose workspace folder** action opens VS Code's folder dialog. Choose the work folder, not `.git`, a version bundle, or the extension's own source folder.

When a VS Code workspace is already open, this chooser saves `skillBuilder.projectRoot` in that workspace's settings. With no workspace open, it asks VS Code to open the selected folder. It does not move existing drafts from another location.

Use one folder while learning. In a multi-folder VS Code workspace, SkillJetty starts from the **first** workspace folder; it does not choose a root based on whichever editor tab is active. Set an explicit `projectRoot` when the intended location would otherwise be ambiguous. In the folder dialog, use its **New folder** control if you need to create an ordinary example folder; no terminal command is required.

### Optional minimal settings JSON

You can use VS Code's **Preferences: Open Workspace Settings (JSON)** instead of the chooser. This is valid JSON; forward slashes avoid Windows backslash escaping. If the file already contains settings, merge the property into its existing outer object and preserve unrelated fields; do not replace the whole file with this example:

```json
{
  "skillBuilder.projectRoot": "C:/AI-Work/SkillJetty-Work"
}
```

In a normal single-folder workspace, workspace settings are stored in `.vscode/settings.json`. A saved multi-folder workspace can store them in its `.code-workspace` file. Keep settings containing personal absolute locations out of public repositories.

## Step 2: connect the online repository

Open **Repository & GitHub settings**. Enter or select the actual repository address, then choose **Connect repository**. **Find my repositories** can list repositories available through the signed-in GitHub CLI account; it is optional when you already know the URL. **Create a repository** creates a new GitHub repository only after you choose its name and visibility and confirm the action.

The remote must have an initial commit and a readable default branch. If you created an entirely empty repository elsewhere, initialize it first, for example with its intended README. SkillJetty detects the default branch; do not type `main` merely because this guide uses it in a diagram.

**Expected result:** the settings show **Registered remote** with the intended address. No skill has been uploaded by connecting it.

GitHub repository URLs, the detected branch and the local project selection are workbench connection data. There is **no declared `skillBuilder.repository` or `skillBuilder.localRepository` VS Code setting** to fill in. Use the workbench controls rather than hand-editing its private connection file.

## Step 3: select the local Git repository

Choose **Choose local project folder…** and select `C:/AI-Work/Skills-Repository`.

- For an existing clone, choose its top folder containing an actual `.git` **directory**. Do not choose `.git` itself, a parent containing several repositories, a skill folder inside the repository, or a linked Git worktree whose `.git` is only a pointer file.
- The repository's `origin` address must match the registered remote. Common GitHub HTTPS and SSH forms are recognized as the same GitHub repository identity.
- For a new local copy, choose an **empty folder**, then use **Git pull** to clone the registered repository there. Selecting the empty folder alone does not create Git history; it can initially report that setup is required.
- A nonempty folder without its own Git repository is preserved and rejected as a clone destination. SkillJetty does not empty or overwrite it.
- Choose a normal visible project path, outside `.codex`, `.skill-workbench`, `.skilljetty-prerelease` and `.skilljetty-beta`. Linked paths/junctions and unexpected Git ownership trust are checked rather than silently accepted.

**Expected result:** **Local project** names the chosen local root. Choosing it does not move your drafts. Selecting a folder is not the same as confirming that it is already synchronized.

The local-project selection is required for **Verify local and remote**, **Git pull** and **Open skill from project…**. Upload can work without a selected local repository by downloading a fresh isolated copy from the registered remote; selecting a matching local repository lets publication reuse already downloaded Git data. You do not need a local repository merely to create/edit/save a skill.

## Step 4: understand Verify, Git pull and Upload

| Action | What it does | What it does not mean |
|---|---|---|
| **Verify local and remote** | Reads local Git identity, origin, branch, upstream, local changes and the remote commit. It reports whether the selected copy is aligned. | It does not fetch files, pull changes, change branches, grant trust or upload a skill. Network access can still be needed to read the remote commit. |
| **Git pull** | Creates the first clone in an empty selected destination, or fetches and advances an existing matching local repository when safe. | It does not import a skill into the draft list, overwrite local edits, merge divergent local work automatically, or submit a PR. |
| **Open skill from project…** | Lets you pick a folder containing that skill's own `SKILL.md`, and copies it into an editable managed draft. | It does not open every skill in the repository, select an entire version bundle, or edit an external source folder in place. |
| **Save package** | Saves a local version bundle under the work folder's `releases` directory. | It does not upload, create a PR, or install the skill into an AI application. |
| **Upload & create PR** | Verifies the reviewed version, prepares an isolated submission, fetches current destination information, uploads its review branch and creates/finds its matching PR. | It does not automatically merge the PR or update the selected local checkout's visible files. |

After another submission is merged on GitHub, use **Git pull** to bring that change into the selected local repository. An upload receipt and a synchronized local checkout are different results.

## The four declared VS Code settings

These are the four keys currently exposed by SkillJetty. Stable and preview share the public extension identity and setting names; they are not separate per-channel keys. Prefer **Workspace** settings for folder-specific choices. VS Code User settings can supply inherited values; a different profile/workspace can keep those choices separate.

### `skillBuilder.projectRoot` — optional work-folder choice

**Default:** `""` (empty).

This is the setting relevant to the current guided draft-and-release workflow. In stable, empty uses the first folder opened in VS Code. A relative value such as `"authoring"` resolves under that first opened folder; an absolute value such as `"C:/AI-Work/SkillJetty-Work"` selects that folder directly. The value is trimmed before resolving it.

It is not the GitHub URL and does not select the local sharing repository. Changing it selects a different set of local workbench data; it does not migrate the old set.

Preview derives an isolated `.skilljetty-prerelease` work folder from this choice, explained below.

### `skillBuilder.skillsDirectory` — legacy skill-folder discovery

**Default:** `"skills"`.

This changes where the older skill-discovery/editor integration looks for skill folders. It **does not change** the current guided workbench's draft directory: guided drafts remain at `<effective work folder>/skills/<skill-name>`.

For stable's legacy integration, a relative value resolves under the effective work folder; an absolute value is honored. An explicitly empty value historically resolves to the effective work folder itself. Whitespace in this setting is treated literally. Do not change it to the sharing repository and expect the guided draft location to follow.

For preview's legacy integration, values are trimmed and confined to the isolated preview work folder. Absolute, empty, `.` or escaping values fall back to its `skills` subfolder. This protects against inherited stable directory settings redirecting preview data.

### `skillBuilder.distDirectory` — legacy ZIP export directory

**Default:** `"dist"`.

This controls the older ZIP-export integration. It **does not redirect** the guided **Save package** result: guided release bundles remain at `<effective work folder>/releases/<skill-name>/<version>`.

Stable's relative/absolute/empty/whitespace behavior matches the legacy `skillsDirectory` rules above. Preview accepts a trimmed contained relative directory; absolute, empty, `.` or escaping values use its `dist` fallback. Most users of the guided workbench can leave this setting at its default.

### `skillBuilder.claudeCodeSkillsDirectory` — legacy Claude Code sync destination

**Default:** `""`, which the older **Sync to Claude Code** integration interprets as the current user's `.claude/skills` directory.

A relative value resolves under the effective work folder. An absolute value selects that location. This particular setting supports `~` and `~/...` home-folder expansion, unlike the other path settings.

The current public Command Palette contributions are **SkillJetty: Open Workbench** and, in stable, **SkillJetty: Show Performance Log**; preview labels the latter **SkillJetty (Pre-release): Show Performance Log**. The older sync command is not exposed there as a current guided action. Setting this value does not run a sync, install a skill, or make the guided Upload button deploy it to Claude Code. Leave it empty unless you deliberately use the older integration and understand that separate action.

This is an external legacy sync destination. Preview's containment rules for `skillsDirectory` and `distDirectory` do not confine it to the preview work folder. Only the explicit older sync action writes to that target; selecting the preview channel or editing this setting does not perform a sync.

### Complete default-shaped example

This example explicitly chooses the work folder and leaves the three integration-specific values at their defaults:

```json
{
  "skillBuilder.projectRoot": "C:/AI-Work/SkillJetty-Work",
  "skillBuilder.skillsDirectory": "skills",
  "skillBuilder.distDirectory": "dist",
  "skillBuilder.claudeCodeSkillsDirectory": ""
}
```

Do not paste `${workspaceFolder}`, environment-variable names or `~` into the other path settings expecting expansion. SkillJetty does not interpolate those values. Use a real absolute path or the documented relative path instead. For Windows backslashes, JSON requires escaping, for example `"C:\\AI-Work\\SkillJetty-Work"`; forward slashes are easier to read.

## Stable and preview: same setting names, different work data

With the example `projectRoot`, the effective roots are:

```text
Stable:   C:/AI-Work/SkillJetty-Work/
Preview:  C:/AI-Work/SkillJetty-Work/.skilljetty-prerelease/
```

The preview normalizes an already-selected preview root instead of appending the suffix twice. A nested selection under old preview/private control storage is normalized to the preview boundary. Stable refuses preview/private roots rather than adopting their contents. Neither channel automatically migrates work data to the other.

![Diagram: stable and preview each keep their own drafts, releases and private connection records.](https://raw.githubusercontent.com/wiki/Mr-GraphnStaff/Skill-builder/images/stable-and-preview.png)

<details>
<summary>Alternative Mermaid version</summary>

```mermaid
flowchart TD
    B["Chosen base: SkillJetty-Work"] --> S["Stable work data directly inside base"]
    B --> P["Preview work data inside .skilljetty-prerelease"]
    S --> SD["Stable drafts, releases and connection"]
    P --> PD["Preview drafts, releases and connection"]
```

</details>

**Text alternative:** stable uses the chosen base itself; preview uses its `.skilljetty-prerelease` child. Each effective root has its own draft/release/private connection data. The same setting name does not imply the data are shared or copied.

Using different VS Code profiles or workspace configurations can help you keep channel choices understandable. Always check the extension channel and selected work folder before moving work manually.

## Git ignore files: useful, but not a cure for a dirty repository

A `.gitignore` file tells Git which otherwise-untracked files not to add by default. It does **not** erase changes already tracked by Git and does not override SkillJetty's local-file preservation checks.

With the recommended sibling-folder arrangement, SkillJetty's work data are outside `Skills-Repository`, so no ignore rule is needed there for the separate drafts. Keep the shared repository focused on its intended published version folders and any deliberate repository-level documents.

If you separately put your **work folder** under version control, consider these private-data exclusions in that work folder's `.gitignore`:

```gitignore
/.skill-workbench/
/.skilljetty-prerelease/
/.skilljetty-beta/
```

These exclude the workbench's private records and preview/local-UAT data. They do not tell you to delete those folders: they can contain drafts' original archives, history and recovery material. Decide separately whether your draft `skills` and local `releases` belong in that repository. Do not publish private skills or local settings by accident.

**If you deliberately use the same root for editing and sharing:** ignored non-control files still count as local work during **Git pull**. Ignoring `skills/`, `releases/` or another draft directory is not enough to make that combined repository safe to pull automatically. SkillJetty specifically tolerates its known untracked/ignored private control folders, but it does not treat arbitrary ignored folders as disposable. Tracked changes still need attention. The pull also rejects incoming private control paths instead of overwriting local records.

Do not solve a warning by deleting your drafts, disabling checks or blindly resetting Git. Preserve or deliberately commit/move the relevant work, or return to separate work and sharing folders. See [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting).

# Repository layout: drafts, saved versions and shared files

<!-- pre-release-0.15-status -->
## Pre-release status — November 3, 2026

**Pre-release 0.15.0 is uploaded; Marketplace catalog validation/visibility is still pending.** The public package matches the reviewed CI988 bytes, but VS Code may still offer preview 0.13.2. Build 988 exceeded its catalog-check window; read-only reconciliation 989 checks that original artifact without uploading again. Production remains 0.12.2. The packaged README was prepared before publication; current verification status is recorded here.

[Plugin exports and archiving](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) explains the new workflow and its limits. Earlier dated release evidence below is retained as history.
<!-- /pre-release-0.15-status -->

Version note: stable **0.12.2** and preview **0.13.2** do not change the directory trees, package layout or copying behavior below; these are branding-only updates.

The preview 0.13.1 settings consolidation does not change these directory layouts or move existing data. Its repository values are configured through the gear; references to workbench repository setup describe stable 0.12.1 and published preview 0.13.0. See the [version-specific settings guide](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup).

This page follows one example skill, **meeting-notes**, through its different locations. Every location has a different purpose. Directory names in the examples are fictional; the structure inside the work folder and published version follows SkillJetty's current guided workflow.

If a diagram does not render in your viewer, its adjacent text/tree gives the same relationships.

## 1. Before importing: the original skill

You might already have:

```text
C:/AI-Work/Original-Skills/       You chose/created this location
└── meeting-notes/               This is a skill folder
    ├── SKILL.md                 Its main file is directly inside the folder
    ├── references/
    │   └── format.md
    └── assets/
        └── example.png
```

To open this skill, select **meeting-notes**, the folder containing `SKILL.md`. Do not select its parent `Original-Skills` or the `references` subfolder. An external original folder is copied into a managed draft; that import does not move or edit the external original. A `.skill` archive can be opened instead.

## 2. Inside the work folder: active drafts and saved local releases

The following is a **stable** work-folder example after importing and saving a version. Some private/optional folders only appear when their corresponding action has been used.

```text
C:/AI-Work/SkillJetty-Work/              You choose this work folder
├── skills/                            SkillJetty's guided editable draft area
│   └── meeting-notes/
│       ├── SKILL.md                    Edit this managed draft
│       ├── references/format.md
│       └── assets/example.png
├── releases/                          SkillJetty's saved local version library
│   └── meeting-notes/
│       └── 1.0.0/
│           ├── source/
│           │   └── meeting-notes/
│           │       ├── SKILL.md        Snapshot; not the active draft
│           │       ├── references/format.md
│           │       └── assets/example.png
│           ├── meeting-notes-1.0.0.skill
│           ├── CHANGELOG.md            Notes for this version
│           ├── release.json            Identity and integrity information
│           └── original.skill          Only when an imported original exists
├── .skill-workbench/                   Private app state; do not share as a skill
│   ├── catalog.json                    Active draft registrations
│   ├── connection.json                 This work folder's sharing connection
│   ├── recovery/                       Conflicting/earlier text edits, when saved
│   ├── publications/                   Recorded upload receipts
│   ├── pull-requests/                  Recorded PR results
│   ├── completed/                     Recoverable finished-draft sessions
│   ├── replaced/                      Recovery copies from replacements
│   ├── git-control/                   Private controls for explicit Git pull
│   └── meeting-notes/
│       └── originals/                 Preserved imported archive, when applicable
└── workbench/                         Optional session data from supporting workflows
```

**What you normally create:** the outer work folder, the skill's content and its version notes through the UI. **What SkillJetty manages:** the internal directories, manifests, records and recovery copies. Do not create a `release.json` or edit the private catalog by hand to register a skill.

The work folder does not need `.git`. Nothing in this tree is automatically uploaded just because it exists. **Save package** prepares a local bundle. The guided bundle location is `releases/<skill>/<version>`, regardless of the legacy `distDirectory` setting.

After successful submission, an unchanged managed draft can be archived under private completed-session storage and disappear from the active list. The saved release remains in the local library. Newer edits that no longer match the submitted version are retained rather than silently cleared.

## 3. The local sharing repository: choose its root

After cloning/pulling the example shared repository:

```text
C:/AI-Work/Skills-Repository/            Select THIS as Local project
├── .git/                              Git creates this directory; do not select it
├── README.md                          Optional deliberate repository document
├── meeting-notes/
│   ├── 1.0.0/
│   │   ├── source/meeting-notes/SKILL.md
│   │   ├── meeting-notes-1.0.0.skill
│   │   ├── CHANGELOG.md
│   │   ├── release.json
│   │   └── original.skill              If the release has an imported original
│   └── 1.1.0/
│       ├── source/meeting-notes/SKILL.md
│       ├── meeting-notes-1.1.0.skill
│       ├── CHANGELOG.md
│       └── release.json
└── another-skill/
    └── 1.0.0/
        └── ...
```

Git tracks the intended repository files, including published version bundles after they reach the relevant branch. `.git` is local Git metadata, not an ordinary tracked folder uploaded into GitHub's file tree. The version folders become visible on the default branch after the PR is merged, not merely because an upload branch exists.

The shared layout starts with **`<skill-name>/<version>` at the repository root**. It does not add a `skills/` prefix. That is different from the work folder's editable `skills/<skill-name>` area.

## 4. The GitHub view of the published version

```text
https://github.com/example/skills
└── meeting-notes/                     Skill name at repository root
    └── 1.0.0/                         A version BUNDLE, not a skill source folder
        ├── source/
        │   └── meeting-notes/          Select THIS to import this version's source
        │       ├── SKILL.md
        │       ├── references/...
        │       └── assets/...
        ├── meeting-notes-1.0.0.skill   Or open this archive as a package
        ├── CHANGELOG.md
        ├── release.json
        └── original.skill             Optional preserved imported archive
```

For **Open skill from project…**, navigate inside the local clone to `meeting-notes/1.0.0/source/meeting-notes` and choose that folder. It has the skill's `SKILL.md` directly inside it. Choosing the repository root or `meeting-notes/1.0.0` does not select a valid source folder for this layout.

To use the `.skill` package route, choose the `.skill` file itself. The original imported archive is provenance; the versioned `meeting-notes-1.0.0.skill` is the rebuilt package for the saved release. The two can contain different bytes when you have edited the draft.

## 5. How a submission travels

![Diagram: save locally, reuse local Git data, fetch remote state, copy and verify the version, push and create a PR; update the local repository later by explicit pull.](https://raw.githubusercontent.com/wiki/Mr-GraphnStaff/Skill-builder/images/submission-sequence.png)

<details>
<summary>Alternative Mermaid version</summary>

```mermaid
sequenceDiagram
    participant D as Editable draft in work folder
    participant V as Saved local version
    participant L as Selected local Git repository
    participant T as Temporary isolated submission copy
    participant G as GitHub review branch and PR
    D->>V: Check and save the versioned files
    L->>T: Reuse downloaded Git data when configured
    T->>G: Fetch current destination information
    V->>T: Copy and verify this version bundle
    T->>G: Push reviewed commit and create or find its PR
    Note over L: Upload does not rewrite the visible local checkout
    Note over G: Review and explicit merge happen separately
    G->>L: Later explicit Git pull updates the local repository
```

</details>

**Text alternative:** a saved version is prepared in the work folder. Upload uses a separate temporary copy, reusing local Git data when available, fetching the current remote and checking the chosen version before pushing it. The temporary copy is not a new permanent work folder you must manage. The configured local repository's visible files are preserved. A later explicit pull updates that local copy after remote changes.

![Diagram: draft, check, local version, review branch, PR, review decision, explicit merge, then guarded branch cleanup.](https://raw.githubusercontent.com/wiki/Mr-GraphnStaff/Skill-builder/images/release-lifecycle.png)

<details>
<summary>Alternative Mermaid version</summary>

```mermaid
flowchart LR
    D["Editable draft"] --> C["Sanity check and sharing summary"]
    C --> P["Saved local version"]
    P --> U["Uploaded review branch"]
    U --> R["PR created or found"]
    R --> A["Review decision"]
    A --> M["Explicit merge allowed by repository rules"]
    M --> B["Delete only the unchanged merged submission branch"]
```

</details>

**Text alternative:** draft → check → local version → upload → PR → review → explicit merge → guarded branch cleanup. A successful earlier arrow does not prove the later steps happened. For example, an uploaded branch can exist while PR creation still needs attention.

## 6. Preview has the same inner structure under a different root

```text
C:/AI-Work/SkillJetty-Work/
├── skills/                            Stable drafts
├── releases/                          Stable local versions
├── .skill-workbench/                   Stable private records
└── .skilljetty-prerelease/             Preview's effective work root
    ├── skills/                        Preview drafts
    ├── releases/                      Preview local versions
    └── .skill-workbench/               Preview private records/connection
```

The preview root is not a directory to choose as stable's work folder or as the local sharing repository. Changing the extension channel does not automatically copy drafts or connection records between these locations.

See [Settings and Repository Setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup) before changing paths, and [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting) before trying to fix a warning by moving or deleting folders.

# Open SkillJetty with the keyboard

> **Delivery status — November 9, 2026:** Stable **0.12.3** and preview **0.15.6** are published and publicly verified. Both include the guided repository connection repair.

Press **Ctrl+Shift+P** on Windows/Linux, or **Cmd+Shift+P** on macOS.

Both repaired channels provide:

| Command | Action |
|---|---|
| **SkillJetty: Open Workbench** | Open the skill workspace without moving files or selecting another repository. |
| **SkillJetty: Connect or Change Repository** | Start the guided GitHub/local-copy connection flow. This does not open generic Settings. |
| **SkillJetty: Show Performance Log** | Open local timing information for troubleshooting. Review/redact before sharing logs. |

In the project screen, **Connect repository** and **Change connection** open the same wizard. Enter the remote, choose an existing local copy or confirm a clone, and review the exact workbench/local/remote mapping.

**Sync repository**, **Open skill from repository**, and GitHub account sign-in/switching are visible actions in the repaired interfaces. Local editing and saving a package do not require sign-in.

Preview additionally retains its existing optional Palette shortcuts for Settings, GitHub account, repository verification, Pull, opening a repository skill, and workbench setup. Do not assume preview's extra commands or plugin/bundle features are part of stable.

Stable keeps its existing skill steps. Preview keeps **Home → Editor → Build / Share**. There is no required sequence of advanced Settings commands to connect a repository.

[Get started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) · [Connect and sync](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup)

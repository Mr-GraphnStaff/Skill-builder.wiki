# Release channels

> **November 22, 2026.** Preview 0.15.7 is being prepared for publication. The table below records the verified channels.

> **Delivery status — November 9, 2026:** Stable **0.12.3** and preview **0.15.6** are published and publicly verified. Both include the guided repository connection repair.

| Channel | Repository-connection repair | Public delivery |
|---|---|---|
| Preview | 0.15.6 | Publicly verified against the reviewed package. The original upload was not repeated. |
| Stable | 0.12.3 | Publicly verified against the reviewed package. The original upload was not repeated. |

Read-only public checks at **23:19:51 UTC on November 9** confirmed both validated channel versions, exact reviewed package bytes and catalog-based channel-switch eligibility. Human UI and either computer's installed state remain unverified.

Preview 0.15.6 is numerically newer than stable 0.12.3. Both channels continue using the existing `DavidFarris.skill-builder` Marketplace listing. The supported business-publisher transfer remains a separate pending decision; no replacement listing or identifier migration is part of this repair.

## What each channel contains

The repository wizard is the same human workflow: **Connect repository → GitHub address → existing local copy or confirmed clone → review the complete mapping**. Workbench files stay separate from the selected local Git repository. Connecting does not upload anything.

Stable preserves its established skill interface. Preview retains its existing redesigned project screen and plugin/bundle exports. Publishing the connection fix to stable does not promote those preview features.

## Change channels in VS Code

Open SkillJetty's extension details and choose **Switch to Pre-Release Version** or **Switch to Release Version**, when available. Channel selection applies to that VS Code profile. It does not move drafts or establish which version an already-open window has loaded.

Save your work, update the intended channel, then use **Developer: Reload Window**. Check the version shown by SkillJetty. Public catalog verification and isolated test installation do not prove that your home or work computer has updated.

See [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) for exact builds, package hashes and checks. Earlier 0.15.5 delivery and retry evidence remains in the historical notes.

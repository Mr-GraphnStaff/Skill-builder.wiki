# Where your work lives

> **Public preview 0.15.8 folder additions — verified November 25, 2026.** `plugin-imports/` retains original `.plugin`/plugin ZIP bytes and hashes; `plugin-drafts/` contains the complete editable copy; `plugin-exports/` holds ZIP/`.plugin` output. Explicit version replacement preserves earlier packages and upload/review receipts in `.skill-workbench/replaced/`. Keep these folders in a workbench backup. Imported archives and recovery data are excluded from the extension package. See [Release Channels](Release-Channels) for current availability.

> **Delivery status — November 9, 2026:** Stable **0.12.3** and preview **0.15.6** are published and publicly verified. Both include the guided repository connection repair.

## Three parts

**Workbench folder** is SkillJetty's background working area. It holds editable drafts, builds, internal records, temporary preparation and recovery. SkillJetty manages its internal folders.

**Local repository** is a separate Git copy on this computer. It contains the shared skill files, saved release bundles or plugin ZIPs tracked by your repository. You select an existing copy or let SkillJetty create one after confirmation.

**Remote repository** is the matching GitHub repository. It is where explicit uploads and Git synchronization go.

For example, use `C:/SkillJetty-Work` for the workbench and `C:/Repositories/skills` for the local Git repository connected to `https://github.com/your-org/skills`. Do not select an individual skill/version folder as the Git root, or select the workbench as that Git root.

## You choose the locations; SkillJetty manages the background files

Choose **Connect repository** or **Change connection** to select the GitHub address and its matching local copy. Full paths and the destination are visible in the summary and confirmation. New connections use separate folders rather than placing the repository inside the workbench.

Existing accepted work remains where it is. There is no automatic folder migration, draft movement, remote replacement or upload when a connection changes. Preview and stable preserve their separate existing work data; changing extension channels does not copy it.

## Different actions mean different results

- **Connect:** verify and save the local/remote pair. An existing copy stays unchanged.
- **Create a local copy:** clone only into the displayed, confirmed new folder.
- **Sync repository:** download remote changes explicitly, protecting local work.
- **Build/save:** create a local package.
- **Upload:** send a reviewed version to GitHub. PR review and merge follow separately.

The workbench does not need to be a Git repository. Do not edit private catalogs or connection records by hand. Preserve recovery folders and upload receipts when troubleshooting.

Preview retains its existing skill/plugin exports; stable retains its established skill packaging. See [Repository Layout](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Repository-Layout) for annotated trees rather than creating those internal folders yourself.

[Get started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) · [Connect and sync](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup)

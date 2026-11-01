# Maintainer update procedure

The wiki's own Git repository is the canonical editable source for these pages. Preserve its history and existing pages. Update through GitHub's wiki editor or a normal wiki-repository checkout; source-code branches and Marketplace packages are separate delivery targets.

## Keep users informed through each release

1. Before delivery begins, add a dated entry to [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes). Update [Home](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Home) and [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels) with the current confirmed stable version, confirmed preview version, and any pending candidate. Use **pending** or **in progress** until publication is verified.
2. State the user-visible problem, affected versions, fix or workaround, remaining uncertainty and safe next action. Keep authentication/access errors, package integrity errors and channel-delivery problems distinct.
3. Before stable publication would overtake the preview version, coordinate an authorized newer preview. Do not treat an older preview in version history as proof that channel switching still works.
4. After publication, verify the exact public identity/version, release versus pre-release flags, Marketplace validation and channel-switch eligibility. Record the verification date and evidence. Separate catalog evidence from local installation, smoke testing and human acceptance.
5. Update Home, Release Channels and Release Notes together after those checks. If delivery fails, leave an explicit failure/pending notice and recovery guidance rather than silently announcing completion.
6. Update [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting) and [Getting Started](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Getting-Started) when a shipped fix changes visible behavior, recovery steps or labels. Cross-check the source changelog and actual released package.
7. Review the rendered wiki, links, spelling, version numbers and status consistency. Commit the wiki update with a descriptive message; preserve the commit ID in the release evidence.

## Publication boundaries

- Wiki publication does not publish extension code or approve a production release.
- A pipeline run, package, catalog entry and a native-loaded extension are separate facts.
- Do not claim installation on users' computers from Marketplace metadata or a disposable test profile.
- Do not put private paths, credentials, private skills, account access details or team/personnel records in this public wiki.
- Respect the current bug-fix-only release freeze and the owner's publication decision.

When a correction is needed, explain it plainly in the release notice and retain the prior context in wiki history.

## Keep the illustrated setup guide accurate

When settings, buttons or folder behavior change, cross-check the four fields shown by **SkillJetty's gear → Extension Settings**, the current manifest defaults and the actual workflow. Keep **Settings and Repository Setup**, **Concepts and Folders**, **Repository Layout** and the optional **Command Palette Walkthrough** consistent. A proposed interface is not the published interface.

The six diagram pictures are generated from their pages' Mermaid blocks by `images/render_diagrams.py` in this wiki repository. Maintainers can regenerate them with `python images/render_diagrams.py` after installing the standard `matplotlib` plotting library in their authoring environment. The renderer keeps layout positions separately; update those positions when changing the set of diagram nodes. Compare the resulting PNG pictures, Mermaid relationships and text alternatives, then verify the actual images on GitHub. The static pictures keep the guide usable when GitHub's interactive Mermaid renderer is unavailable.

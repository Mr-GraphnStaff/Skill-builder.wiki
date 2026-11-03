# Start with a skill or plugin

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

## Open SkillJetty

Run **SkillJetty: Open Workbench** in VS Code. These steps describe preview **0.15.3**; the status above says whether it is public yet. Stable 0.12.2 keeps its established interface; see [its settings guide](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup).

## Make a plugin

1. Click **Build a plugin** on Start.
2. Open a **.skill file**, open a **skill folder**, or choose a saved skill. If your local repository is connected, **Choose a skill from your repository** opens its folder picker. A skill folder contains **SKILL.md directly**; do not choose the Git repository root or a version-history parent. Your original files stay unchanged.
3. Click **Check this skill for the plugin**, then **Review plugin**. You can edit the skill first if needed.
4. Review the plugin name and description, choose any additional saved skills, then click **Save plugin ZIP**. SkillJetty suggests its release number; optional publisher details can stay closed.

**Done shows the saved ZIP.** It is created when Save finishes. GitHub setup is not needed, and saving does not install it into Claude.

## Make a skill instead

Choose **Create a skill**, fill in its name, purpose and instructions, then create the draft. Edit, run **Sanity check**, continue to the summary and **Save package on this computer**. You can also open an existing skill to edit a copy.

## Keep your work local

Repository settings are only needed for sharing. A repository warning does not prevent local creation, editing or saving. **Repository and file locations (optional)** shows the paths; the gear opens settings.

If SkillJetty asks for a work location, choose a new workbench or explicitly open one you already initialized. Existing accepted repository setups can continue as they are. New explicit workbench selections are remembered for that VS Code workspace; later folder-setting changes take priority. Existing files are not moved or adopted automatically.

## Share later

For a plugin, **Upload to GitHub (optional)** is separate from **Save plugin ZIP**. Configure its destination with the gear when needed. Verify and Pull are explicit commands; saving settings does not run them. A pull request and its merge are separate actions. See [repository setup](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Settings-and-Repository-Setup).

## What the check means

The check verifies structure and file identity. It does not run an AI model, test the plugin in Claude, or perform security scanning. Public-directory/app requirements are in an optional report; they are separate from saving a private local plugin.

[Plugin details and recovery](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Plugin-Exports-and-Archiving) · [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting)

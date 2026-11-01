# Getting started with SkillJetty

Install **SkillJetty — Agent Skills Studio** by DavidFarris from the [official Marketplace listing](https://marketplace.visualstudio.com/items?itemName=DavidFarris.skill-builder). Check [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels) before selecting the public preview.

## Make a local skill

1. Open your intended work folder in VS Code, then open SkillJetty from its activity icon or run **SkillJetty: Open Workbench**.
2. Create a skill or open an existing `.skill` package or skill folder. Use **Load skills** to show saved work when needed.
3. Edit `SKILL.md` and any supporting text files. Existing nested folders and binary files are preserved; binary files are not editable as text.
4. Run the **Sanity check**. It checks the skill's structure and file identity. It does not run an AI model, prove compatibility with an application, or replace a security scanner.
5. Review the sharing summary and version notes. Choose **Save package** to keep the result on your computer.

Repository setup is optional for local creation, editing and packaging. Your extension version and your skill's version are separate numbers.

## Share through GitHub

1. Connect the intended skills repository in **Repository & GitHub settings** and select its actual local project folder.
2. Sign in with the GitHub account that has access to that repository. Git access and VS Code's GitHub session must both work.
3. Review the file summary and version notes, then choose **Upload & create PR**. An optional reviewer request sends a notification to that reviewer.
4. Read the receipt. An upload creates or updates a review branch; a PR is a separate recorded result.
5. Review the PR. Approval alone does not merge it. Use **Merge PR and delete branch** only when that exact submission is ready and your repository rules permit it.

The repository stores a folder for each skill/version containing its `.skill` package, source snapshot, version notes and integrity manifest. Imported original package bytes are also preserved where applicable. Replacing a chosen version keeps recovery/history rather than silently discarding the earlier contents.

## Follow progress and recover work

**Activity** shows the current workflow's real steps and the next action. A new skill workflow starts a new list. Canceled or failed opening attempts retain useful prior context.

If upload succeeds but PR creation fails, use **Check PRs** and the saved receipt before attempting another upload. Saved drafts and recoverable versions are retained when a step cannot finish. See [Troubleshooting](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Troubleshooting) for recovery guidance.

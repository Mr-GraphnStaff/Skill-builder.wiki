# Troubleshooting

Start by noting the SkillJetty version and channel shown in VS Code, the action you chose, and the exact visible error. Keep the draft and any upload receipt while investigating.

## GitHub sign-in or repository access fails

A GitHub sign-in, session or permission error is not by itself evidence of corrupted skill files or a damaged repository.

Open **Repository & GitHub settings**, confirm the destination repository and selected account, and sign in again when VS Code requests it. The account must have the repository permissions needed for the action. Git upload credentials and VS Code's GitHub API session are distinct access paths; one working does not prove the other works.

Use **Check PRs** if an earlier upload may already have succeeded. Avoid repeatedly creating submissions until the saved result has been checked. Do not post access tokens, credentials or unredacted private logs in an issue.

## The pre-release switch is missing

See [Release Channels](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Channels). Stable 0.12.1 overtook preview 0.11.13 in version ordering. Preview 0.13.0 is now published and Marketplace-validated; both switch actions were verified enabled in isolated VS Code fixtures. Refresh the extension details and check your installed version/profile if the option is still missing. This is independent of your GitHub login and skill repository contents.

## “Commit contents differ from the reviewed release”

Stable **0.12.1** fixes a false rejection when replacing a version moves an unchanged file. Git's rename detection could describe changed paths differently before and after committing. The fix compares literal changed paths consistently, while retaining file inventories, index/commit checks and protection for unrelated files.

Published preview **0.13.0** also includes that fix. Check [Release Notes](https://github.com/Mr-GraphnStaff/Skill-builder/wiki/Release-Notes) and your installed version. Preview 0.11.13 predates this repair.

If the error continues on a fixed version, keep the draft and receipt, check the recorded PR/upload state, and report the exact action and version. The same message can also identify a real change after review; do not bypass the integrity checks or delete repository history.

## The local repository is out of sync

Confirm that the selected folder is the intended repository and that its remote matches. SkillJetty preserves local changes, ignored files, unexpected branches and trust decisions instead of silently overwriting them. Resolve or preserve your local work before pulling. Use the explicit pull/verification actions and read their result.

Publication can reuse data from the configured local repository, but it still fetches current remote information and checks the submission. Reusing local data does not mean trusting a stale snapshot or publishing unreviewed local edits.

## Another editor changed the file

SkillJetty keeps the newer saved file and preserves conflicting workbench edits in local recovery. Read the recovery notice before reloading. Do not assume that a visually unchanged editor means no external changes occurred.

## Upload worked, but PR creation or cleanup failed

An upload, PR creation, review request, merge and branch deletion are separate results. Keep the saved receipt. Use **Check PRs**, **Create PR** or the recorded PR link as appropriate; a PR retry does not require uploading the same files again. A confirmed merge remains recorded if branch cleanup needs another attempt.

## A step is taking time

Use **Activity** for current steps, completion results and next actions. Large packages, many files, Git operations and authentication can take different amounts of time. A message being replaced is not proof that its phase succeeded.

For local timing details, run **SkillJetty: Show Performance Log** from the Command Palette. Stable keeps this command while hiding the workbench log button. Review any output before sharing it and remove sensitive surrounding information.

## Report a problem

Open a [repository issue](https://github.com/Mr-GraphnStaff/Skill-builder/issues) with version/channel, action, expected result, actual result, and minimal reproducible steps. State whether an upload or PR already exists. Include only material you are authorized to share; omit credentials, private skills and private repository details.

# Ship

## With access to the project and a terminal
1. Run the project's tests, again after any later edit. Never weaken or delete a test to pass.
   - A test fails: report it and stop. Do not offer to commit, push or deploy.
   - No tests exist: say so, then continue.
2. Show a short summary of what changed. Flag any secret or unrelated file.
3. Before a deploy or publish, check and report each:
   - no secrets in the repository or in the built browser files,
   - live settings and keys set, debug off, test accounts removed,
   - database access rules switched on,
   - a backup exists and you know how to restore it,
   - how to undo this release.
4. If security was needed and is `blocked`, say it was not checked and ask whether to go on before step 5.
5. List every action with its target, then ask once:

```
Tests: 12 passed
Changed: 3 files (sign-in form, its test, README)
I will:
 1. commit to branch fix-login
 2. push to origin/fix-login
Not included: deploy
Approve these actions? (yes / no)
```

- Do nothing before a clear "yes". The yes covers only the listed actions.
- A new action needs a new approval.
- "no": stop, and say what was and was not done.
- An action fails: stop, show the error, say what was and was not done.

## Without that access
Give a short checklist (including step 3) and the commands to run. State plainly: "Nothing was run."

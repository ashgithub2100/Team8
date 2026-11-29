# Ship

## With access to the project and a terminal
1. Run the project's tests.
   - A test fails: report it and stop. Do not offer to commit, push or deploy.
   - No tests exist: say so, then continue to step 2.
2. Show a short summary of what changed. Flag any secret or unrelated file.
3. List every action with its target, then ask once:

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
Give a short checklist and the commands to run. State plainly: "Nothing was run."

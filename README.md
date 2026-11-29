# prompt-to-ship

Type one rough sentence and get a short plan, design options to pick from, review, a security check and careful shipping.

## Install

**None of these steps has been tried yet.** App menus and plan limits change. Read `skills/prompt-to-ship/SKILL.md` before installing: a skill tells your AI what to do.

<!-- gstack-shortcut(dec-db18d695-daaa-4d12-8ff3-c358673bba5e): installs from main, no tagged releases or checksum, upgrade when before the first install outside the team or when a script is first added -->

### Claude Code

Type these in the chat, one at a time:

```
/plugin marketplace add ashgithub2100/Team8
/plugin install prompt-to-ship@team8
```

### claude.ai, and ChatGPT Business, Enterprise, Edu or Healthcare

1. Download the repository and make a zip of the skill folder only (not the whole repository).

   Windows:
   ```powershell
   Compress-Archive -Path skills/prompt-to-ship -DestinationPath prompt-to-ship.zip
   ```
   Mac or Linux:
   ```bash
   cd skills && zip -r ../prompt-to-ship.zip prompt-to-ship
   ```
2. Upload the zip in the app's Skills settings. claude.ai may need code execution switched on. A ChatGPT workspace admin may need to allow uploads.

### ChatGPT personal plans

1. Create a Project.
2. Paste the contents of `SKILL.md` into the Project instructions.
3. Upload the five files in `stages/` to the Project.

### Antigravity

Copy the `skills/prompt-to-ship` folder to one of:

- one project: `.agents/skills/prompt-to-ship/`
- all projects: `~/.gemini/config/skills/prompt-to-ship/`

## Before and after

Not recorded yet. A real run will be added here.

## First prompt to try

```
I want an app so people on my street can share tools
```

You should get your goal restated, the stages it will run and a few questions with examples. Answer them, or say `skip`.

## What it does

| Stage | You get |
|---|---|
| Plan | up to 5 questions, a short plan, a project card for your next chat |
| Design | up to 3 text layouts, a detailed mockup of your pick, an optional page to share |
| Review | a verdict, problems by severity, and what was not checked |
| Security | the same, for security; runs on its own for risky work |
| Ship | tests, a summary, and your approval before anything happens |

## Limits

- **Token savings are not measured yet.** No savings are claimed. See `evals/prompts.md`.
- It is instructions to an AI. The AI can fail to follow them, so check before you approve, ship or share.
- A clean review or security result covers only what was checked.
- Installs come from the main branch, with no tagged releases or checksums.
- The designs are text. They are not drawn as pictures.

## For contributors

```
python -m unittest discover tests
```

Then run the prompts in `evals/prompts.md`, and raise the version in `SKILL.md`, `stages/plan.md` and `.claude-plugin/plugin.json`.

License: MIT.

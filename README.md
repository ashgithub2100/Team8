# Team8 skills

Two separate skills. Install either or both.

- **prompt-to-ship** helps you build. It uses extra tokens where the job needs them.
- **token-saver** shortens ordinary chat. It does not apply while you build.

# prompt-to-ship

For people building websites and apps by describing what they want. It plans, designs, writes code with common breach gaps closed from the start, tests, checks security and privacy, and ships carefully.

## Install

**None of these steps has been tried yet.** App menus and plan limits change. Read `skills/prompt-to-ship/SKILL.md` before installing: a skill tells your AI what to do.

<!-- gstack-shortcut(dec-db18d695-daaa-4d12-8ff3-c358673bba5e): installs from main, no tagged releases or checksum, upgrade when before the first install outside the team or when a script is first added -->

### Claude Code

Type these in the chat, one at a time:

```
/plugin marketplace add ashgithub2100/Team8
/plugin install prompt-to-ship@team8
/plugin install token-saver@team8
```

The plugin runs one command each time a session starts: it prints [`hooks/reminder.txt`](hooks/reminder.txt) so the AI remembers to use the skill. token-saver does the same with [its short rules](token-saver/skills/token-saver/SKILL.md). Read `hooks/` and `token-saver/hooks/` before installing.

For other apps, add token-saver the same way using the folder `token-saver/skills/token-saver`, or paste its rules into your custom instructions.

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
3. Upload the seven files in `stages/` to the Project.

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

You should get one or two questions, or a plan with its guesses listed and two layouts to pick from.

## What it does

**While it writes code**, it keeps secrets out of the browser, checks who owns what, turns on database access rules, guards against injected input, limits login attempts and trusts the server for prices. It tells you what it added.

| Stage | You get |
|---|---|
| Investigate | the cause of a bug before any fix |
| Plan | at most 2 questions, then screens, data, steps, edge cases and protections |
| Design | 2 small text layouts to pick from, an optional page to share |
| Review | a verdict, problems by severity, and what was not checked |
| Test | your main user flows tried, including the awkward cases |
| Security | eleven common breach areas checked; runs on its own for risky work |
| Privacy | what you store about people, how to delete it, a draft notice |
| Ship | tests, a go-live checklist, and your approval before anything happens |

## Limits

- **prompt-to-ship is not a token saver.** Its replies are sized to the job. See [the measurements](evals/results.md).
- token-saver has had only a small test, and another app may ignore it.
- **Loading is not guaranteed.** In Claude Code the plugin adds a reminder when a session starts, and it then loaded on 10 of 10 test prompts. Other apps have no such reminder: add "Use the prompt-to-ship skill for any website or app work" to your custom or project instructions. This is untested.
- It can announce a check and not get to it. Ask for the report if you do not see one.
- It lowers the chance of common mistakes. It cannot make an app secure, and it is not a professional security audit or legal advice.
- It is instructions to an AI. The AI can fail to follow them, so check before you approve, ship or share.
- A clean review or security result covers only what was checked.
- Installs come from the main branch, with no tagged releases or checksums.
- The designs are text. They are not drawn as pictures.

## For contributors

```
python -m unittest discover tests
```

Then run the prompts in `evals/prompts.md`, and raise the version in `SKILL.md` (both places) and `.claude-plugin/plugin.json`. token-saver has its own version in `token-saver/.claude-plugin/plugin.json`.

License: MIT. Some rules are adapted from gstack; see [NOTICE.md](NOTICE.md).

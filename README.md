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
```

The plugin runs one command each time a session starts: it prints [`hooks/reminder.txt`](hooks/reminder.txt) so the AI remembers to use the skill. Read `hooks/` before installing.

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

You should get a short reply: one or two questions, or a plan with its guesses listed and two layouts to pick from.

## What it does

**While it writes code**, it keeps secrets out of the browser, checks who owns what, turns on database access rules, guards against injected input, limits login attempts and trusts the server for prices. It tells you what it added.

| Stage | You get |
|---|---|
| Investigate | the cause of a bug before any fix |
| Plan | at most 2 questions, a short plan, a one-line card for your next chat |
| Design | 2 small text layouts to pick from, an optional page to share |
| Review | a verdict, problems by severity, and what was not checked |
| Test | your main user flows tried, including the awkward cases |
| Security | ten common breach areas checked; runs on its own for risky work |
| Privacy | what you store about people, how to delete it, a draft notice |
| Ship | tests, a go-live checklist, and your approval before anything happens |

## Limits

- **Cheaper, not fewer tokens.** In our 10-prompt test it cost 19% less and wrote 44% less than without it, but total tokens were 9% higher. See [the measurement](evals/results.md).
- Replies are deliberately short. Ask when you want detail.
- **Loading is not guaranteed.** In Claude Code the plugin adds a reminder when a session starts, and it then loaded on 10 of 10 test prompts. Other apps have no such reminder: add "Use the prompt-to-ship skill for any website or app work" to your custom or project instructions. This is untested.
- It can announce a check and not get to it, for example while it waits for your design pick. Ask for the report if you do not see one.
- It lowers the chance of common mistakes. It cannot make an app secure, and it is not a professional security audit or legal advice.
- It is instructions to an AI. The AI can fail to follow them, so check before you approve, ship or share.
- A clean review or security result covers only what was checked.
- Installs come from the main branch, with no tagged releases or checksums.
- The designs are text. They are not drawn as pictures.

## For contributors

```
python -m unittest discover tests
```

Then run the prompts in `evals/prompts.md`, and raise the version in `SKILL.md` (both places) and `.claude-plugin/plugin.json`.

License: MIT. Some rules are adapted from gstack; see [NOTICE.md](NOTICE.md).

# Token measurement

Date: 2026-11-29. Claude Code 2.1.268, Sonnet, the 10 prompts in `prompts.md`, two turns each, one run per prompt. Script: `measure.py`.

**Version 0.3.0 costs about 19% less than no pack and writes about 44% less. It does not use fewer tokens in total:** input is higher, though most of it is cached and cheap.

## Version 0.3.0: short replies, fewer questions

| Total over 10 prompts | Without | 0.3.0 |
|---|---|---|
| Cost (US dollars) | 0.974 | 0.790 |
| Output tokens | 44,570 | 25,008 |
| Input tokens | 499,959 | 568,945 |
| Input plus output | 544,529 | 593,953 |
| Model turns | 48 | 52 |
| Prompts where the pack loaded | - | 10 of 10 |

Three runs of near-identical 0.3.0 drafts cost 0.800, 0.764 and 0.790; the table shows the final files. The "without" figures come from one earlier run the same day. Replies were shorter on purpose, and only a few were read for quality.

## Earlier versions

| Total over 10 prompts | Without | Version 0.1.0 | Version 0.2.0 |
|---|---|---|---|
| Input tokens | 499,959 | 771,111 | 591,361 |
| Output tokens | 44,570 | 41,217 | 40,747 |
| Cost (US dollars) | 0.974 | 1.050 | 0.991 |
| Model turns | 48 | 74 | 54 |
| Prompts where the pack loaded | - | 9 of 10 | 6 of 10 |

Version 0.2.0 against no pack: input +18%, output -9%, cost +2%.
Version 0.2.0 against 0.1.0: input -23%, output -1%, cost -6%.

On the six prompts where 0.2.0 loaded: input +23%, output -2%, cost +6% against no pack. So the overall figures flatter the pack.

## Version 0.2.1: reminder at session start

Same prompts and script, same day, with-pack runs only. The "without" figures are the earlier ones.

| Total over 10 prompts | Without | 0.2.0 | 0.2.1 |
|---|---|---|---|
| Input tokens | 499,959 | 591,361 | 636,296 |
| Output tokens | 44,570 | 40,747 | 37,528 |
| Cost (US dollars) | 0.974 | 0.991 | 0.987 |
| Model turns | 48 | 54 | 64 |
| Prompts where the pack loaded | - | 6 of 10 | 10 of 10 |

0.2.1 against no pack: input +27%, output -16%, cost +1%. Still no saving.

Two unrelated requests (a recipe, a capital city) did not load the pack.

Some replies still listed a security stage and ended, waiting for a design pick, without saying it was not yet run.

## Why input rises
Each file the AI reads is another request, and each request carries the whole conversation again. Version 0.2.0 asks its first questions without reading a file and reads stage files together.

## Problems the 0.2.0 run exposed
- The pack loaded on only 6 of 10 prompts. It did not load for "get this ready to release", which then gave no plan.
- On two prompts it announced a security stage but did not read `security.md`.
- On one prompt it announced security and privacy and delivered neither.
- `review`, `qa`, `ship` and `investigate` were never read by these prompts.

## Limits of this measurement
- One run per prompt, so differences of a few percent are noise.
- Empty project folder, no file writing: it judges plans, not working code.
- The tester's own global `CLAUDE.md` was read in some runs.
- The "without" runs could use Claude Code's built-in skills.
- Nothing was measured in claude.ai, ChatGPT or Antigravity.

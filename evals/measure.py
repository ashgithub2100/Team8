"""Token comparison: the prompts in prompts.md, run without and with the pack.

Each run is two turns in a clean headless Claude Code session. This spends
real usage on your account.

    python evals/measure.py --out results.jsonl --arms without with
"""
import argparse
import json
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLLOW_UP = (
    "Use sensible guesses for anything I have not said (mobile-friendly web app, "
    "small group, no payments unless I mentioned them). Do not write files. Give "
    "me your plan now, and if it has screens, show how they should look."
)


def prompts():
    section = (ROOT / "evals" / "prompts.md").read_text(encoding="utf-8")
    section = section.split("## Token comparison")[1]
    return {int(n): text.strip() for n, text in re.findall(r"^(\d+)\. (.+)$", section, re.M)}


def turn(text, cwd, plugin, model, session):
    cmd = [shutil.which("claude"), "-p", "--model", model, "--output-format", "stream-json",
           "--verbose", "--setting-sources", "project", "--strict-mcp-config",
           "--tools", "Skill,Read", "--allowedTools", "Skill,Read"]
    for path in plugin or []:
        cmd += ["--plugin-dir", str(path)]
    if session:
        cmd += ["--resume", session]
    done = subprocess.run(cmd, input=text, cwd=cwd, capture_output=True,
                          encoding="utf-8", timeout=600)
    events = [json.loads(line) for line in done.stdout.splitlines() if line.startswith("{")]
    result = next((e for e in events if e.get("type") == "result"), None)
    if result is None or result.get("is_error"):
        raise RuntimeError((done.stderr or done.stdout)[-500:])
    tools = [block["name"] for e in events if e.get("type") == "assistant"
             for block in e["message"]["content"] if block.get("type") == "tool_use"]
    return result, tools


def run(job):
    number, text, arm, plugin, model = job
    row = {"prompt": number, "arm": arm, "model": model, "input": 0, "output": 0,
           "cost_usd": 0.0, "api_calls": 0, "cache_write": 0, "cache_read": 0, "tools": [], "replies": []}
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as cwd:
            session = None
            for message in (text, FOLLOW_UP):
                result, tools = turn(message, cwd, plugin if arm == "with" else None, model, session)
                session = result["session_id"]
                usage = result["usage"]
                row["input"] += (usage["input_tokens"] + usage["cache_creation_input_tokens"]
                                 + usage["cache_read_input_tokens"])
                row["output"] += usage["output_tokens"]
                row["cache_write"] += usage["cache_creation_input_tokens"]
                row["cache_read"] += usage["cache_read_input_tokens"]
                row["cost_usd"] += result["total_cost_usd"]
                row["api_calls"] += result["num_turns"]
                row["tools"] += tools
                row["replies"].append(result["result"])
    except Exception as error:  # record the failed run and keep the others
        row["error"] = str(error)
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--arms", nargs="+", default=["without", "with"], choices=["without", "with"])
    parser.add_argument("--ids", nargs="+", type=int)
    parser.add_argument("--plugin", nargs="+", default=[str(ROOT), str(ROOT / "token-saver")])
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--parallel", type=int, default=4)
    args = parser.parse_args()
    chosen = prompts()
    jobs = [(n, chosen[n], arm, args.plugin, args.model)
            for n in (args.ids or sorted(chosen)) for arm in args.arms]
    with ThreadPoolExecutor(args.parallel) as pool, open(args.out, "a", encoding="utf-8") as out:
        for row in pool.map(run, jobs):
            out.write(json.dumps(row) + "\n")
            out.flush()
            print(row["prompt"], row["arm"], row.get("error", "ok"), row["input"], row["output"],
                  round(row["cost_usd"], 4), flush=True)


if __name__ == "__main__":
    main()

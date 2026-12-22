#!/usr/bin/env python3
"""Tally the gh333 lifecycle probe runs (draw-steel-elements #333).

For each run, in this order (so every cell the jobs file calls completed has its log):

    gh api --paginate repos/SteelCompendium/draw-steel-elements/actions/runs/<id>/jobs --jq '.jobs[]' > <id>.jobs.jsonl
    gh run download <id> -R SteelCompendium/draw-steel-elements -D <fresh dir>

then:

    python3 -I tally333.py --run <dir> <id>.jobs.jsonl [--run <dir> <id>.jobs.jsonl ...]

A red cell is red whatever its cause. Exit 1 when any cell is red, a completed cell has no log, a job conclusion and
its log disagree, or a log or job matches nothing; exit 0 otherwise (cells not completed yet do not change it).
"""
import argparse
import datetime
import json
import os
import re
import statistics
import sys

PREFIX = "OBSIDIAN-LIFECYCLE "
RE_CELL_NAME = re.compile(r"^p(\d+)-c(\d+)$")
RE_HOST = re.compile(r"^GH333-HOST cell=p(\d+)-c(\d+) attempt=(\d+) (.*)$")
RE_ARTIFACT = re.compile(r"^log-p(\d+)-c(\d+)-(\d+)$")
RE_RESULT = re.compile(r"^OBSIDIAN-LIFECYCLE (G-S[0-9A-Za-z]+) (ok \(|FAIL: )(.*)$")
RE_START = re.compile(r"^OBSIDIAN-LIFECYCLE start: .*, (\d+) scenario\(s\)$")
RE_DONE = re.compile(r"^OBSIDIAN-LIFECYCLE done: (\d+)/(\d+) ok, (\d+) failed$")
RE_PART = re.compile(r"obsidian-lifecycle\.mjs --part=(\d+)/(\d+)")


def read_jobs(path):
    """Job objects from JSON lines, or from the concatenated pages `gh api --paginate` prints without --jq."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    decoder, pos, jobs = json.JSONDecoder(), 0, []
    while True:
        while pos < len(text) and text[pos].isspace():
            pos += 1
        if pos >= len(text):
            return jobs
        obj, pos = decoder.raw_decode(text, pos)
        jobs.extend(obj["jobs"] if "jobs" in obj else [obj])


def parse_log(path):
    log = {"path": path, "cell": None, "host": "", "results": [], "start": None, "done": None, "env": [], "part": None}
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    fail = None  # the FAIL entry that following non-marker lines belong to
    for line in lines:
        if line.startswith(PREFIX):
            fail = None
        m = RE_HOST.match(line)
        if m:
            log["cell"] = (int(m[1]), int(m[2]), int(m[3]))
            log["host"] = m[4]
            continue
        m = RE_RESULT.match(line)
        if m:
            entry = {"id": m[1], "ok": m[2] != "FAIL: ", "text": m[3]}
            log["results"].append(entry)
            fail = None if entry["ok"] else entry
            continue
        m = RE_START.match(line)
        if m:
            log["start"] = int(m[1])
            continue
        m = RE_DONE.match(line)
        if m:
            log["done"] = (int(m[1]), int(m[2]), int(m[3]))
            continue
        if line.startswith(PREFIX + "environment:"):
            log["env"].append(line[len(PREFIX + "environment: "):])
            continue
        if fail is not None:
            fail["text"] += "\n" + line
            continue
        m = RE_PART.search(line)
        if m:
            log["part"] = int(m[1])
    if log["cell"] is None:  # no host line: the artifact's folder name, when gh made one
        m = RE_ARTIFACT.match(os.path.basename(os.path.dirname(path)))
        if m:
            log["cell"] = (int(m[1]), int(m[2]), int(m[3]))
    return log


def find_logs(folder):
    out = []
    for root, _, files in os.walk(folder):
        out.extend(os.path.join(root, f) for f in files if re.match(r"^lifecycle-part\d+\.log$", f))
    return sorted(out)


def minutes(start, end):
    if not start or not end:
        return None
    parse = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return (parse(end) - parse(start)).total_seconds() / 60


def spread(values):
    values = [v for v in values if v is not None]
    if not values:
        return "-"
    return f"{min(values):.1f}/{statistics.median(values):.1f}/{max(values):.1f}"


def scenario_step(job):
    return next((s for s in job.get("steps", []) if s["name"].startswith("Lifecycle scenarios")), None)


def problems_of(job, part, log):
    """Where the job's conclusion and its log do not tell the same story."""
    out = []
    step = scenario_step(job)
    green = job["conclusion"] == "success"
    clean = (
        log["done"] is not None
        and log["done"][2] == 0
        and log["done"][0] == log["done"][1]
        and not log["env"]
        and all(r["ok"] for r in log["results"])
    )
    if green and not clean:
        out.append("job succeeded but the log is not a clean pass")
    if not green and clean:
        failed = [s["name"] for s in job.get("steps", []) if s.get("conclusion") not in ("success", "skipped", None)]
        out.append(f"job is {job['conclusion']} but the log is a clean pass (failed steps: {', '.join(failed) or 'none'})")
    if step is not None and step.get("conclusion") == "success" and not clean:
        out.append("scenario step succeeded but the log is not a clean pass")
    fails = sum(1 for r in log["results"] if not r["ok"])
    if log["done"] is not None:
        ok, total, failed = log["done"]
        if (ok, failed) != (len(log["results"]) - fails, fails):
            out.append(f"done line says {ok} ok / {failed} failed, the log has {len(log['results']) - fails} ok / {fails} FAIL lines")
        if log["start"] != total:
            out.append(f"done line counts {total} scenarios, the start line {log['start']}")
        if len(log["results"]) != total:
            out.append(f"{total - len(log['results'])} scenario(s) of {total} have no result line")
    if log["part"] is not None and log["part"] != part:
        out.append(f"the log ran part {log['part']}, the job is part {part}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", nargs=2, action="append", required=True, metavar=("DIR", "JOBS"))
    args = ap.parse_args()

    cells, pending, missing, disagree, env_errors, orphans = [], 0, [], [], [], []
    for folder, jobs_file in args.run:
        logs = {}
        for path in find_logs(folder):
            log = parse_log(path)
            if log["cell"] is None or log["cell"] in logs:
                orphans.append(f"{path}: {'no cell identity' if log['cell'] is None else 'second log for the same cell'}")
                continue
            logs[log["cell"]] = log
        for job in read_jobs(jobs_file):
            m = RE_CELL_NAME.match(job["name"])
            if not m:
                orphans.append(f"job {job['id']} {job['name']!r} is not a probe cell")
                continue
            part, copy = int(m[1]), int(m[2])
            log = logs.pop((part, copy, job.get("run_attempt", 1)), None)
            if job["status"] != "completed":
                pending += 1
                continue
            step = scenario_step(job)
            cell = {
                "part": part,
                "name": job["name"],
                "run": job["run_id"],
                "job": job["id"],
                "conclusion": job["conclusion"],
                "job_min": minutes(job.get("started_at"), job.get("completed_at")),
                "step_min": minutes(step.get("started_at"), step.get("completed_at")) if step and step.get("conclusion") != "skipped" else None,
                "log": log,
            }
            cells.append(cell)
            where = f"{cell['name']} run {cell['run']} job {cell['job']}"
            if log is None:
                failed = [s["name"] for s in job.get("steps", []) if s.get("conclusion") not in ("success", "skipped", None)]
                missing.append(f"{where}: {job['conclusion']} (failed steps: {', '.join(failed) or 'none'})")
                continue
            disagree.extend(f"{where}: {p}" for p in problems_of(job, part, log))
            env_errors.extend(f"{where}: {e}" for e in log["env"])
        orphans.extend(f"{log['path']}: log with no job of that cell and attempt in {jobs_file}" for log in logs.values())

    red = [c for c in cells if c["conclusion"] != "success"]
    print(f"cells: {len(cells)} completed, {len(cells) - len(red)} green, {len(red)} red, {pending} not completed")

    print("\nPER PART (minutes are min/median/max)")
    print(f"{'part':<5}{'done':>5}{'green':>6}{'red':>5}{'no done:':>9}  {'job min':<16}{'scenario step min':<18}")
    for part in sorted({c["part"] for c in cells}):
        mine = [c for c in cells if c["part"] == part]
        bad = sum(1 for c in mine if c["conclusion"] != "success")
        nodone = sum(1 for c in mine if c["log"] is None or c["log"]["done"] is None)
        print(
            f"{part:<5}{len(mine):>5}{len(mine) - bad:>6}{bad:>5}{nodone:>9}  "
            f"{spread([c['job_min'] for c in mine]):<16}{spread([c['step_min'] for c in mine]):<18}"
        )

    scenarios = {}
    for c in cells:
        for r in c["log"]["results"] if c["log"] else []:
            s = scenarios.setdefault(r["id"], {"part": c["part"], "runs": 0, "ok": 0, "fails": []})
            s["runs"] += 1
            if r["ok"]:
                s["ok"] += 1
            else:
                s["fails"].append((c, r["text"]))
    print(f"\nPER SCENARIO ({len(scenarios)} seen)")
    print(f"{'part':<5}{'scenario':<10}{'runs':>5}{'ok':>5}{'FAIL':>5}")
    for name, s in sorted(scenarios.items(), key=lambda kv: (kv[1]["part"], kv[0])):
        print(f"{s['part']:<5}{name:<10}{s['runs']:>5}{s['ok']:>5}{len(s['fails']):>5}")
    print("\nFAIL LINES")
    any_fail = False
    for name, s in sorted(scenarios.items()):
        for c, text in s["fails"]:
            any_fail = True
            print(f"  {name} {c['name']} run {c['run']} job {c['job']}: {text[:1500]}")
    if not any_fail:
        print("  none")

    print("\nRED CELLS")
    for c in red:
        print(f"  {c['name']} run {c['run']} job {c['job']}: {c['conclusion']}; {c['log']['host'] if c['log'] else 'no log'}")
    if not red:
        print("  none")

    hits = {}
    for c in cells:
        if c["log"]:
            key = (re.search(r'cpu="([^"]*)"', c["log"]["host"]) or ["", "?"])[1], (re.search(r"cache-hit=(\w+)", c["log"]["host"]) or ["", "?"])[1]
            hits[key] = hits.get(key, 0) + 1
    print("\nHOSTS (cpu, cache hit): " + ("; ".join(f"{cpu}, {hit}: {n}" for (cpu, hit), n in sorted(hits.items())) or "none"))

    for title, items in (
        ("EXIT-2 ENVIRONMENT ERRORS", env_errors),
        ("CELLS WITH A MISSING LOG", missing),
        ("JOB / LOG DISAGREEMENTS", disagree),
        ("UNMATCHED", orphans),
    ):
        print(f"\n{title}: {len(items)}")
        for item in items:
            print(f"  {item}")
    return 1 if red or missing or disagree or orphans else 0


if __name__ == "__main__":
    sys.exit(main())

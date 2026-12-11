"""Print the status of Arize task runs listed as "<label> <task_id> <run_id>" lines in a file."""

import json
import subprocess
import sys

NAMES = {"p6K3Jt": "goal", "o3M2pw": "cmd_acc", "pxLzRz": "retrieval", "o2YWJB": "grounding",
         "pwRytt": "no_unfilled", "aS2hL": "consent", "pNcUZ4": "entity"}

for line in open(sys.argv[1]):
    label, _task, run = line.split()
    out = subprocess.run(["ax", "tasks", "get-run", run, "-o", "json"], capture_output=True, text=True).stdout
    d = json.loads(out[out.index("{"):])
    name = next((n for s, n in NAMES.items() if d["task_id"].endswith(s)), d["task_id"][-6:])
    reason = (d.get("failure_reason") or "")[:90]
    print(f"{label:12} {name:12} {d.get('status'):10} ok {d.get('num_successes')} err {d.get('num_errors')} "
          f"skip {d.get('num_skipped')} started {(d.get('run_started_at') or '')[11:19]} {reason}")

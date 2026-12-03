"""Learned controllers and Token Passing on the large warehouse of Ma et al. (2017), as a Kaggle
script kernel (author 2026-11-26). push_bench_large.sh fills in the part and uploads a dataset
with code.tar (the bench-learned worktree, uncommitted code, so no git clone), runs.tar (the
trained run folders, spec and the one checkpoint each) and jobs_<part>.txt (one line of
arguments to scripts/ma2017_learned.py per run). One dataset serves all five parts. WORKERS runs play at once. A run that is still going at the
time limit is stopped and left out; every finished run is one row in rows/<part>.jsonl.
"""

import os
import shlex
import subprocess
import sys
import tarfile
import time

START = time.time()
PART = "@PART@"        # dec, comm, section, central or tp
WORKERS = @WORKERS@
HOURS = 11.0           # the author's limit, under Kaggle's 12 h. No new run after this


def run(cmd, **kwargs):
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd, check=True, **kwargs)


os.chdir("/kaggle/working")
# Kaggle may hand a tar over as the file or already unpacked (it unpacked both on the first try,
# 2026-11-26), so both are looked for. The input is read-only, so the folders are copied.
import shutil
found = {}
for root, dirs, files in os.walk("/kaggle/input"):
    for name in ("code.tar", "runs.tar", f"jobs_{PART}.txt"):
        if name in files:
            found[name] = os.path.join(root, name)
    if "COMMIT.txt" in files and "pyproject.toml" in files:
        found["code"] = root
    if {"dec", "comm"} <= set(dirs):  # the runs folder, whatever Kaggle named it
        found["runs"] = root
for name, folder in (("code", "code.tar"), ("runs", "runs.tar")):
    target = f"/kaggle/working/{name}"
    if name in found:
        shutil.copytree(found[name], target)
    elif folder in found:
        with tarfile.open(found[folder]) as tar:
            tar.extractall("/kaggle/working")
    else:
        sys.exit(f"no {name} folder or {folder} in /kaggle/input")
if f"jobs_{PART}.txt" not in found:
    sys.exit(f"no jobs_{PART}.txt in /kaggle/input")
print("inputs", found, flush=True)
run([sys.executable, "-m", "pip", "install", "-q", "-e", "code", "ray[rllib]==2.57.0"])
print("code", open("code/COMMIT.txt").read().strip(), "on", os.cpu_count(), "cores", flush=True)

ROWS = f"/kaggle/working/rows/{PART}.jsonl"
LOGS = "/kaggle/working/logs"
os.makedirs(os.path.dirname(ROWS), exist_ok=True)
os.makedirs(LOGS, exist_ok=True)
jobs = [line.split() for line in open(found[f"jobs_{PART}.txt"]) if line.strip()]
print(len(jobs), "runs,", WORKERS, "at once", flush=True)

env = dict(os.environ, PYTHONPATH="src", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
           PYTHONUNBUFFERED="1", SLAP_WAREHOUSE_STORE="/kaggle/warehouses_store")
os.makedirs(env["SLAP_WAREHOUSE_STORE"], exist_ok=True)
running = []   # (process, name, log handle)
done = stopped = 0
next_job = 0
while next_job < len(jobs) or running:
    for item in list(running):
        process, name, log = item
        if process.poll() is not None:
            log.close()
            running.remove(item)
            done += process.returncode == 0
            print(f"{time.strftime('%H:%M:%S')} {name} exit {process.returncode}", flush=True)
    elapsed = time.time() - START
    if elapsed > HOURS * 3600:
        for process, name, log in running:
            process.kill()
            log.close()
            stopped += 1
            print(f"{name} stopped at the time limit", flush=True)
        break
    while next_job < len(jobs) and len(running) < WORKERS:
        args = jobs[next_job]
        next_job += 1
        name = "_".join(a for a in args if not a.startswith("/") and not a.startswith("--"))[:80]
        name = f"{next_job:03d}_{name}"
        tmp = f"/tmp/ray_{next_job}"
        os.makedirs(tmp, exist_ok=True)
        log = open(f"{LOGS}/{name}.log", "w")
        cmd = [sys.executable, "scripts/ma2017_learned.py", *args, "--out", ROWS]
        print(time.strftime("%H:%M:%S"), "+", shlex.join(cmd), flush=True)
        running.append((subprocess.Popen(cmd, cwd="code", env=dict(env, RAY_TMPDIR=tmp),
                                         stdout=log, stderr=subprocess.STDOUT), name, log))
    time.sleep(15)

left = len(jobs) - next_job
print(f"finished {done}, stopped {stopped}, not started {left}", flush=True)
if stopped == 0 and left == 0:
    open("/kaggle/working/rows/done", "w").write(f"{PART}\n")
import shutil
shutil.rmtree("/kaggle/working/code", ignore_errors=True)
shutil.rmtree("/kaggle/working/runs", ignore_errors=True)

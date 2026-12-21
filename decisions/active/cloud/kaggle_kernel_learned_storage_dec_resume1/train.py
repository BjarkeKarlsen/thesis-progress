"""Learned storage under the decentralised controller, on Kaggle (CPU script kernel).

The storage policy is the learner (its own PPO loop, training/storage_ppo.py). Every episode is
routed by the 2M-step decentralised controller of fleet 16 trained under congestion-aware
storage, frozen (checkpoint_000010 of congestion_long, the one chosen by [A60]), and plays the
warehouse of its seed for 16 000 steps. The credit is the whole service time of the put-away and
of the picks that take its units. Output: /kaggle/working/run, with progress.jsonl and
checkpoints/. A run that hits HOURS before ITERATIONS continues in a second kernel (RESUME_FROM).
"""

import os
import shutil
import subprocess
import sys

# ------------------------------------------------------------------ settings
BRANCH = "feat/learned-storage"
HOURS = 10.5                 # the loop stops after the first iteration past this, with a checkpoint
ITERATIONS = 100
EPISODES = 4                 # episodes an iteration, one per worker
HORIZON = 16000              # steps an episode, the length the router was trained on
CREDIT = "service"           # "loaded", "service" or "putaway"
WORKERS = 4
# To continue: add the first kernel as "kernel_sources" in kernel-metadata.json and set the path
# of its run folder here. The script prints the inputs it finds.
# Kaggle mounts a kernel's output under /kaggle/input/notebooks/<user>/<kernel>/, so find the
# run folder by its latest checkpoint rather than naming the path.
import glob
RESUME_FROM = next(iter(sorted(
    os.path.dirname(os.path.dirname(p))
    for p in glob.glob("/kaggle/input/**/run/checkpoints/latest.pt", recursive=True)
)), None)
assert RESUME_FROM, "the first kernel's run folder is not among the inputs"
print("resume from", RESUME_FROM, flush=True)


def run(cmd, **kwargs):
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd, check=True, **kwargs)


os.chdir("/kaggle/working")
inputs = [os.path.join("/kaggle/input", d) for d in os.listdir("/kaggle/input")] if os.path.isdir("/kaggle/input") else []
print("inputs:", inputs, flush=True)
run(["git", "clone", "--depth", "1", "--branch", BRANCH,
     "https://github.com/BjarkeKarlsen/slap-mapd-coupling.git", "code"])
run([sys.executable, "-m", "pip", "install", "-q", "-e", "code", "ray[rllib]==2.57.0"])
COMMIT = subprocess.run(["git", "-C", "code", "rev-parse", "HEAD"],
                        capture_output=True, text=True).stdout.strip()
print(COMMIT, "on", os.cpu_count(), "cores", flush=True)

RUN = "/kaggle/working/run"
if RESUME_FROM:
    shutil.copytree(RESUME_FROM, RUN)
os.makedirs(RUN, exist_ok=True)
with open(f"{RUN}/commit.txt", "a") as f:
    f.write(f"{COMMIT} {BRANCH} learned storage, router decentralised congestion_long ckpt 10, "
            f"horizon {HORIZON}, {EPISODES} episodes, credit {CREDIT}\n")

# ------------------------------------------------------------------ the warehouse tables and the router
STORE = "/tmp/warehouses"
router = None
for root_dir in inputs:
    for root, dirs, files in os.walk(root_dir):
        if "pool_key.txt" in files:
            key = open(os.path.join(root, "pool_key.txt")).read().strip()
            target = os.path.join(STORE, key)
            if not os.path.isdir(target):
                shutil.copytree(root, target,
                                ignore=shutil.ignore_patterns("pool_key.txt", "dataset-metadata.json"))
            print("warehouse tables", key, len(os.listdir(target)), "files", flush=True)
        if "checkpoint_000010" in dirs and router is None:
            router = os.path.join(root, "checkpoint_000010")
        # The router dataset is one tar file, since a dataset upload skips sub-folders.
        if "router_run.tar.gz" in files and router is None:
            import glob
            import tarfile
            with tarfile.open(os.path.join(root, "router_run.tar.gz")) as archive:
                archive.extractall("/tmp/router")
            found = glob.glob("/tmp/router/decentralised_congestion/PPO_*/checkpoint_000010")
            router = found[0] if found else None
assert router, "the router dataset (slap-router-f16-dec-cng-long) is not among the inputs"
assert os.path.exists(router), router
print("router", router, flush=True)

# ------------------------------------------------------------------ train
env = dict(os.environ, SLAP_WAREHOUSE_STORE=STORE, PYTHONUNBUFFERED="1",
           OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
# The workers play the router on the GPU when the kernel has one (training/storage_ppo.py). The
# episode is the same on either device. Compare the time of iteration 1 with the CPU run's 663 s.
has_gpu = subprocess.run([sys.executable, "-c", "import torch; print(torch.cuda.is_available())"],
                         capture_output=True, text=True).stdout.strip() == "True"
print("cuda available:", has_gpu, flush=True)
if has_gpu:
    env["SLAP_ROUTER_DEVICE"] = "cuda"
cmd = [sys.executable, "scripts/storage_pilot.py", "train", "--config", "unused",
       "--router", router, "--out", RUN, "--iterations", str(ITERATIONS),
       "--workers", str(WORKERS), "--horizon", str(HORIZON), "--max-hours", str(HOURS),
       "--checkpoint-every", "5", "--set", f"episodes_per_iteration={EPISODES}",
       "--set", f"credit={CREDIT}"]
if RESUME_FROM:
    cmd += ["--resume", f"{RUN}/checkpoints/latest.pt"]
print("+", " ".join(cmd), flush=True)
with open(f"{RUN}/train.log", "a") as log:
    process = subprocess.Popen(cmd, cwd="code", env=env, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True, bufsize=1)
    for line in process.stdout:
        log.write(line)
        log.flush()
        print(line, end="", flush=True)
    code = process.wait()

# ------------------------------------------------------------------ finish
last = 0
try:
    import json
    with open(f"{RUN}/progress.jsonl") as f:
        last = json.loads(f.readlines()[-1])["iteration"]
except Exception:
    pass
print("exit code", code, "last iteration", last)
if code == 0 and last >= ITERATIONS:
    open(f"{RUN}/done", "w").write(f"kaggle, commit {COMMIT}\n")
    print("Finished. Download the run folder.")
else:
    print("Not finished. Continue it with RESUME_FROM, see kaggle.md.")
shutil.rmtree("/kaggle/working/code", ignore_errors=True)

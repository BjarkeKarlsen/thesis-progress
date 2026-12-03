#!/usr/bin/env bash
# The large warehouse of Ma et al. (2017) on Kaggle (author 2026-11-26): four learned controllers
# and Token Passing, 100 to 500 agents, 50 tasks per timestep, seeds 0 to 4.
#   push_bench_large.sh data            build and upload the one dataset (code, runs, job lists)
#   push_bench_large.sh PART            push kernel slap-bench-large-PART (dec, comm, section,
#                                       central, tp). Exits 1 if Kaggle refuses (5 CPU sessions)
# The code is the bench-learned worktree as it is on disk (uncommitted), sent in the dataset.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
W=$HOME/worktrees/bench-learned
T=$HOME/thesis_runs/training/fleet_16
DATA=bjarkekarlsen/slap-bench-large-data
SEEDS="0 1 2 3 4"; FLEETS="100 200 300 400 500"; H=10000
# part : run folder : checkpoint, the same as the small-map benchmark
RUNS="dec:decentralised/congestion_long:checkpoint_000010
comm:decentralised_comm/congestion_long_part2:checkpoint_000002
section:section/congestion_long_part2:checkpoint_000011
central:centralised/congestion_long:checkpoint_000013"

if [ "$1" = data ]; then
  work=$(mktemp -d); mkdir -p $work/data $work/code $work/runs
  cp -r $W/src $W/scripts $W/pyproject.toml $W/README.md $W/requirements.txt $work/code/
  find $work/code -name __pycache__ -prune -exec rm -rf {} +
  echo "$(git -C $W rev-parse HEAD) plus uncommitted large-map code, $(date '+%F %T')" > $work/code/COMMIT.txt
  tar -C $work -cf $work/data/code.tar code
  for r in $RUNS; do
    IFS=: read part rel ck <<< "$r"
    src=$T/$rel; ckp=$(ls -d $src/*/PPO_*/$ck)
    dst=$work/runs/$part/${ckp#$src/}
    mkdir -p "$(dirname $dst)"; cp $src/*_spec.json $work/runs/$part/; cp -r $ckp $dst
    k=/kaggle/working/runs/$part/${ckp#$src/}
    : > $work/data/jobs_$part.txt
    for s in $SEEDS; do for m in $FLEETS; do
      echo "/kaggle/working/runs/$part $k --agents $m --frequency 50 --seed $s --horizon $H --map large" >> $work/data/jobs_$part.txt
    done; done
  done
  : > $work/data/jobs_tp.txt
  for s in $SEEDS; do for m in $FLEETS; do
    echo "--tp-only --agents $m --frequency 50 --seed $s --horizon $H --map large" >> $work/data/jobs_tp.txt
  done; done
  tar -C $work -cf $work/data/runs.tar runs
  cat > $work/data/dataset-metadata.json <<J
{"title": "slap-bench-large-data", "id": "$DATA", "licenses": [{"name": "CC0-1.0"}]}
J
  ls -la $work/data
  if kaggle datasets status $DATA >/dev/null 2>&1; then
    kaggle datasets version -p $work/data -m "bench large $(date '+%F %T')"
  else
    kaggle datasets create -p $work/data
  fi
  for i in $(seq 1 30); do
    s=$(kaggle datasets status $DATA 2>&1 || true); echo "dataset: $s"
    case "$s" in *ready*) break;; esac; sleep 20
  done
  rm -rf $work; exit 0
fi

part=$1; slug=slap-bench-large-$part
work=$(mktemp -d); mkdir -p $work/kernel
sed -e "s/@PART@/$part/" -e "s/@WORKERS@/${WORKERS:-4}/" $here/bench_large.py > $work/kernel/bench.py
cat > $work/kernel/kernel-metadata.json <<J
{"id": "bjarkekarlsen/$slug", "title": "$slug", "code_file": "bench.py", "language": "python",
 "kernel_type": "script", "is_private": true, "enable_gpu": false, "enable_tpu": false,
 "enable_internet": true, "dataset_sources": ["$DATA"],
 "competition_sources": [], "kernel_sources": []}
J
out=$(kaggle kernels push -p $work/kernel 2>&1); echo "$out"
rm -rf $work
grep -q "successfully pushed" <<< "$out"

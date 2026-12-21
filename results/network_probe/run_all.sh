#!/bin/bash
export SLAP_WAREHOUSE_STORE=$HOME/thesis_runs/warehouses OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
OUT=/home/bjarkek/thesis_runs/network_probe_2026-12-21
SCRIPT=/home/bjarkek/Documents/thesis/thesis-progress/scripts/network_probe/probe.py
PY=$HOME/.venvs/rl/bin/python
run_one() {  # name run ckpt
  export RAY_TMPDIR=/var/tmp/ray_probe_$1
  $PY $SCRIPT influence $HOME/thesis_runs/training/fleet_16/decentralised/$2 --checkpoint $3 --steps 3000 --every 5 --seeds 0 1 2 --output $OUT/$1_influence.jsonl > $OUT/$1_influence.log 2>&1
  $PY $SCRIPT ablate $HOME/thesis_runs/training/fleet_16/decentralised/$2 --checkpoint $3 --steps 4000 --seeds 0 1 2 3 --output $OUT/$1_ablate.jsonl > $OUT/$1_ablate.log 2>&1
  echo done $1 > $OUT/$1.done
}
run_one fixed fixed_long 10 &
run_one demand demand_long 5 &
run_one congestion congestion_long 10 &
wait

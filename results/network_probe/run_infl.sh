#!/bin/bash
export SLAP_WAREHOUSE_STORE=$HOME/thesis_runs/warehouses OMP_NUM_THREADS=2 MKL_NUM_THREADS=2
OUT=$HOME/thesis_runs/network_probe_2026-12-21
S=/home/bjarkek/Documents/thesis/thesis-progress/scripts/network_probe/probe.py
PY=$HOME/.venvs/rl/bin/python
one() { RAY_TMPDIR=/var/tmp/ray_probe_$1 $PY $S influence $HOME/thesis_runs/training/fleet_16/decentralised/$2 --checkpoint $3 --steps 3000 --every 5 --seeds 0 1 2 --output $OUT/$1_influence.jsonl > $OUT/$1_influence.log 2>&1; }
one fixed fixed_long 10 & one demand demand_long 5 & one congestion congestion_long 10 &
wait; echo ok > $OUT/influence2.done

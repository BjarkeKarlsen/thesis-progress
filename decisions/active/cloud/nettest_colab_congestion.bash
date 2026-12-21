#!/usr/bin/env bash
# The network test (memory 64 and width 64, decentralised without messages, fleet 16) under
# congestion-aware storage, on Colab, one run after the other (never two at once). The fixed and
# demand runs of the same test are on Kaggle (kaggle_kernel_nettest_*). The code is the pushed
# branch feat/recurrent-memory and the network is set by a patch of the fleet 16 config
# (nettest_patches/). SUFFIX keeps each run apart from the baseline folder
# fleet_16/decentralised/congestion, which `start` would otherwise continue.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
COMMIT=${COMMIT:-87d7505f231ba67db42390315d6f5026fda17bce}
for variant in mem64 wide64; do
    export COMMIT SUFFIX=_$variant PATCH=$HERE/nettest_patches/$variant.patch
    session=nettest-$variant
    bash "$HERE/colab_cli/colab.bash" start "$session" 16 decentralised congestion || exit 1
    bash "$HERE/colab_cli/colab.bash" watch "$session" 16 decentralised congestion || exit 1
done

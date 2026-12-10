#!/bin/bash
set -eu
ulimit -c 0
mkdir -p "/tmp/复算 SDK"
cp -R '/tmp/仅 Wiki/gpu_wiki/examples/.' "/tmp/复算 SDK"
cd "/tmp/复算 SDK/disassembly"
ptxas --version | tail -2
ptxas -arch=sm_103a blockscaled.ptx -o probe.cubin
cuobjdump --dump-sass probe.cubin > probe.sass
python3 -I -S -B sass_offsets.py blockscaled.ptx probe.sass
cd "../profiling"
ncu_dir=/opt/nvidia/nsight-compute/2025.4.1
capture="$ncu_dir/extras/samples/instructionMix/sobelFloat.ncu-rep"
PYTHONPATH="$ncu_dir/extras/python" python3 -B ncu_action.py "$capture" --range-index 0 --action-index 0 --pc 0x7ff17525d470
for group in memory instructions; do
  cd "/tmp/复算 SDK/$group"
  if [[ "$group" = memory ]]; then src=pointer_chase; else src=warp_issue; fi
  nvcc -O3 -std=c++17 -arch=sm_103 -lineinfo "$src.cu" -o probe
  nvcc -O3 -std=c++17 -arch=sm_103 -lineinfo --cubin "$src.cu" -o probe.cubin
  nvdisasm probe.cubin > probe.sass
  cuobjdump --dump-sass probe > executable.sass
  if [[ "$group" = memory ]]; then
    ./probe --self-check 65536 262145
    grep -m1 -E 'LDG\.E' probe.sass
    set +e; ./probe 65536 262145; rc=$?; set -e
  else
    grep -m1 -E 'SHFL\.BFLY' probe.sass
    set +e; ./probe; rc=$?; set -e
  fi
  printf '%s device/driver exit %s\n' "$src" "$rc"
  test "$rc" = 77
done

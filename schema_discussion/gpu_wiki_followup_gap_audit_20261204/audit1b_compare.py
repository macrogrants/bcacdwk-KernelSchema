"""Construct cases to probe the documented comparison order in a pinned helper. No GPU."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

helper = Path(sys.argv[1]) / "athanor/profiler/compare.py"
before = {"tag":"b", "bench":{"gbps":100}, "speed_of_light":{"dur_ns":100}}
variants = {
    "opposite_directions": {"bench":{"gbps":110}, "speed_of_light":{"dur_ns":120}},
    "duration_only":       {"bench":{}, "speed_of_light":{"dur_ns":80}},
    "failed_after":        {"bench":{"gbps":200,"correct":"0/1"}, "speed_of_light":{"dur_ns":80}},
    "no_checks":           {"bench":{"gbps":200,"correct":"0/0"}, "speed_of_light":{"dur_ns":80}},
}
with tempfile.TemporaryDirectory() as tmp:
    a, b = (Path(tmp)/n for n in ["a","b"])
    a.write_text(json.dumps(before))
    for key, report in variants.items():
        b.write_text(json.dumps(report | {"tag":"a"}))
        lines = subprocess.check_output([sys.executable, helper, a, b], text=True).splitlines()
        print(key, next(x for x in lines if x.startswith("  after correct=")).strip(),
              next(x for x in lines if x.startswith("VERDICT:")))

"""Replay the frozen host selection and profiling summaries on a CPU."""
import collections
import csv
import io
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
PREFIX = "kernel_wiki/aka-cuda-operators-20261030/operators/gemm/"
DENSE = "484902855fe7be82a74fe7c394503d1d7d222dbb"
GROUPED = "24d2b3d3ca9d4907c4e7efd9607cf78cfb1a52b2"


def source(revision, file):
    return subprocess.check_output(["git", "show", revision + ":" + PREFIX + file], cwd=ROOT)


def grouped_counts():
    total = collections.Counter()
    for case in range(10):
        blob = source(GROUPED, f"grouped/fp8_scaled_grouped_gemm/performance/ncu/{case}.csv")
        rows = list(csv.reader(io.StringIO(blob.decode())))
        header = next(i for i, row in enumerate(rows) if "launch__occupancy_limit_shared_mem" in row)
        launches = [dict(zip(rows[header], row)) for row in rows[header+1:] if row and row[0].isdigit()]
        assert len(launches) == 5
        for launch in launches:
            value = lambda key: int(launch[key].replace(",", ""))
            assert value("launch__occupancy_limit_shared_mem") == 1
            assert value("device__attribute_multiprocessor_count") == 148
            total[value("launch__shared_mem_per_block_dynamic")] += 1
    assert total == {232448: 20, 230400: 10, 214016: 20}, total
    return dict(total)


def dense_counts():
    source_text = source(DENSE, "dense/bf16_nvfp4_gemm/candidate/kernels.cu").decode()
    start = source_text.index("  const int mt = (M + tc::BM - 1)")
    end = source_text.index("  g_last_use = use;", start)
    block = source_text[start:end]
    expressions = re.sub(r"//[^\n]*|/\*.*?\*/", "", block, flags=re.S)
    constants = sorted(set(re.findall(r"\b(\w+)::(\w+)", expressions)))
    assert len(constants) == 22
    declarations = []
    for namespace, name in constants:
        section = source_text.index("namespace " + namespace + " {")
        number = re.search(r"\b" + name + r"\s*=\s*(\d+)\s*[,;]", source_text[section:section+7500])
        assert number, (namespace, name)
        declarations.append(f"namespace {namespace} {{ constexpr int {name} = {number[1]}; }}")
    probe = """
#include <cstdint>
#include <cstdio>
#include <utility>
#include <algorithm>
using std::min;
constexpr unsigned CU_TENSOR_MAP_L2_PROMOTION_L2_128B=1;
using std::max;
"""
    probe += "\n".join(declarations)
    probe += """
std::pair<int,int> select_cfg(int M, int N, int K, int cc, int sms, int cfg) {
auto cc_major_minor = [cc](){return cc;};
auto sm_count = [sms](){return sms;};
uint32_t g_l2promo=0; // Only written by the source slice; the selector does not read it.
"""
    probe += block + "\nreturn {use, sk_pick};\n}\n"
    probe += """
int main(){
 int nks[][2]={{4096,12288},{6656,2560},{8192,2560},{12288,4096},{24576,4096}};
 for(int sms : {48,128,148,192,256}) for(auto& nk : nks) for(int m=1;m<=8192;m++) {
   auto [cfg,sk] = select_cfg(m,nk[0],nk[1],103,sms,0);
   std::printf("%d %d %d %d %d %d\\n",sms,m,nk[0],nk[1],cfg,sk);
 }
 for(auto& nk:nks) for(int m=1;m<=8192;m++) if(select_cfg(m,nk[0],nk[1],100,148,0).first!=1) return 2;
}
"""
    counts = collections.defaultdict(collections.Counter)
    witnesses = {}
    with tempfile.TemporaryDirectory() as directory:
        cpp = Path(directory) / "select.cpp"
        binary = cpp.with_suffix("")
        cpp.write_text(probe)
        subprocess.run(["g++","-std=c++17","-O2",str(cpp),"-o",str(binary)],check=True)
        for line in subprocess.check_output([str(binary)]).splitlines():
            sms,m,n,k,cfg,sk = map(int,line.split())
            counts[sms][cfg] += 1
            if (sms,m,n,k) in {(128,1025,6656,2560),(148,64,8192,2560),(148,513,4096,12288)}:
                witnesses[sms,m,n,k] = (cfg,sk)
    assert all(sum(c.values())==40960 and 76 not in c for c in counts.values())
    assert 101 not in counts[148] and witnesses[128,1025,6656,2560][0] == 101
    assert counts[148][144] == 800 and witnesses[148,64,8192,2560] == (144,2)
    assert witnesses[148,513,4096,12288] == (144,3)
    return {sms:dict(sorted(c.items())) for sms,c in counts.items()}, witnesses


if __name__ == "__main__":
    print("Grouped dynamic shared bytes and launch counts", grouped_counts())
    counts,witnesses=dense_counts()
    print("Dense auto configuration counts", counts)
    print("Dense (SMs,M,N,K) to (configuration, split_count)", witnesses)
    certificate=json.loads(source(DENSE,"dense/bf16_nvfp4_gemm/performance/CERTIFIED_BEST.json"))
    print("Certificate (suite, pass, case count, geomean microseconds)",
          [(s,certificate[s]["full_pass"],len(certificate[s]["latency_us"]),certificate[s]["geomean_us"]) for s in ("fixed","domain")])

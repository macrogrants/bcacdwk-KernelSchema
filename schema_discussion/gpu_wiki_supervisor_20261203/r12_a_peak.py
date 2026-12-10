"""区分 ATH 按形态推导及官方额定。独立重放占用模型。"""
from r12_a_ath import query
from r12_a_common import *

rows=[]
for precision in ["fp4","bf16"]:
    for form in ["ss","ts"]:
        args=["derive","peak_tflops","--precision",precision,"--operand-form",form]
        j,h=query(args)
        v=j["gemm_peak_by_operand_form"]
        ref=j["per_precision"][precision]
        val=v["selected_peak_tflops"][precision]
        assert v["selected_operand_form"]==form and val==v["per_operand_form"][form]["peak_tflops"][precision]
        rows.append([" ".join(args),form,precision,ref["peak_tflops"],val,ref["unit"],v["cadences"]["mma_pipe_occupancy_cyc"]["value"],v["cadences"]["tcgen05_cp_cyc_per_cp"]["value"],h,"ATH 推导、原授权受众。MMA 与 cp cadence 由本模型使用，功耗与 workload 独立。"])
write("peak","query operand precision raw_peak selected_peak unit mma_cadence cp_cadence response_sha256 applicability",rows)
proc=subprocess.run(["python","-B",str(D/"r07_a_occupancy.py")],capture_output=True,check=True)
assert proc.stdout==(D/"r07_a_occupancy.tsv").read_bytes()

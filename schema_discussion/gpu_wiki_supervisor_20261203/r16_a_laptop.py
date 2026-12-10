"""Make the newly identified Laptop card reachable through the standard per-card entry."""
from r16_a_measurements import *
def run():
    page='hardware/nvidia/RTX-3080-Laptop_hardware_datasheet.md'
    target='microbench/nvidia/RTX-3080-Laptop/attention.md'
    h=link(L,'kernels/hgemm/README.md',242,250,'具名 Laptop 及操作系统')
    f=link(L,'kernels/flash-attn/README.md',138,177,'具名 attention 配置及输出')
    doc='# NVIDIA GeForce RTX 3080 Laptop · 作者实机与已知工况\n\n<a id="identity"></a>\n\nLeetCUDA 的 HGEMM 记录给出的设备全名是 NVIDIA GeForce RTX 3080 Laptop，环境为 Windows WSL2。它用 64×64 warp tile、16 条 WMMA m16n16k16 和 thread-block swizzle 与默认 Tensor Core cuBLAS 比较。该记录未列驱动版本、板卡功率、实际时钟、显存容量或启用 SM 数。'+h+'\n\n<a id="workloads"></a>\n\n同项目在单独的 attention 输出中把原卡写为 NVIDIA RTX 3080 Laptop。D=64、B=1、H=8、N=8192、热身 1 次及测量 10 次时，共用 Q/K/V 的二级流水为 2.532172 ms、55.34 TFLOP/s。这是作者按整次调用给出的算法速率。HGEMM 的 WSL2 标注只关联它自己的运行。'+f+'\n\n[各形状与实现的同窗对照](../../'+target+'#attn-148) · [Wiki 入口](../../README.md)'
    p=W/page
    if p.exists():assert p.read_text()==doc+'\n'
    else:p.write_text(doc+'\n')
    inject(target,'[RTX 3080 Laptop 的身份及作者运行条件](../../../'+page+'#identity)','RTX-3080-Laptop_hardware_datasheet.md')
if __name__=='__main__':run()

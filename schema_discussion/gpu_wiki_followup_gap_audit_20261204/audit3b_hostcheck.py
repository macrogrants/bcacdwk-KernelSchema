from __future__ import annotations
from pathlib import Path
from types import SimpleNamespace
from dataclasses import dataclass
from typing import *
import ast,contextlib,ctypes,io,json,math,subprocess,sys,tempfile
import torch
d=Path(__file__).parent
ref=next((Path.home()/'gpu_wiki_collect_20261203/h1/aka').glob('*/reference-projects'))
def src(repo, rev, path):
    return subprocess.check_output(['git','-C',str(repo),'show',rev+':'+path],text=True)
def defs(repo,rev,path,names):
    tree=ast.parse(src(repo,rev,path)); nodes=[n for n in tree.body if hasattr(n,'name') and n.name in names]
    for n in nodes:
        if n.name not in ('BwdConfig',): n.decorator_list=[]
    assert len(nodes)==len(names)
    exec(compile(ast.Module(nodes,[]),path,'exec'),globals())
fi='0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf'; fa='6f644f9eb89c0572887986187cb0efca285a50f5'; ath='4b36474c3b9525e96d13427d5a241792c306bb60'
defs(ref/'flashinfer',fi,'flashinfer/utils.py',{'FP4Tensor','check_shape_dtype_device','ceil_div','round_up'})
defs(ref/'flashinfer',fi,'flashinfer/prefill.py',{'trtllm_batch_context_with_kv_cache','_check_block_tables_shape'} if 'def _check_block_tables_shape' in src(ref/'flashinfer',fi,'flashinfer/prefill.py') else {'trtllm_batch_context_with_kv_cache'})
if '_check_block_tables_shape' not in globals():
    defs(ref/'flashinfer',fi,'flashinfer/utils.py',{'_check_block_tables_shape'})
seen=[]
def get_trtllm_gen_fmha_module():
    return SimpleNamespace(trtllm_paged_attention_context=lambda *args:seen.append(args))
def get_device_sm_count(_): return 148
q=torch.empty((4,8,128),dtype=torch.float8_e4m3fn)
k=torch.empty((1,2,16,128),dtype=torch.float16)
def call(dtype=q.dtype,**kw):
    ar=torch.tensor([0,4],dtype=torch.int32)
    return trtllm_batch_context_with_kv_cache(q.to(dtype), (k,k), torch.empty(2048,dtype=torch.uint8),torch.tensor([[0]],dtype=torch.int32),torch.tensor([4],dtype=torch.int32),4,4,1.,1.,1,ar,ar,enable_pdl=False,**kw)
o=call(out_dtype='nvfp4',o_sf_scale=2.)
assert o.data.shape==(4,8,64) and o.scale.shape==(128,64) and o.scale_start_index==0
old=FP4Tensor(o.data,o.scale,124,q.shape)
o2=call(out=old,o_sf_scale=2.)
assert o2 is not old and o2.data is old.data and o2.scale is old.scale
try: FP4Tensor(o.data,o.scale,125,q.shape)
except ValueError as exc: print('T4 first invalid 125:',str(exc))
else: raise AssertionError()
call(out_dtype='nvfp4',o_sf_scale=0.)
print('NVFP4 zero scale argument index 12',seen[-1][12]); assert seen[-1][12]==-1.
for supplied in [False,True]:
    for want in [False,True]:
        buf=torch.zeros(4,24)[:,1::3] if supplied else None
        y=call(dtype=torch.float16,lse=buf,return_lse=want)
        passed=seen[-1][-3]; strides=seen[-1][-2:]
        assert isinstance(y,tuple)==want and (not supplied or passed is buf)
        assert (passed is None)==(not supplied and not want)
        if want: assert passed is y[1]
        print('LSE supplied/requested',supplied,want,'strides',strides)
        if supplied: assert strides==(24,3)
defs(ref/'flashinfer',fi,'flashinfer/cascade.py',{'merge_state_in_place'})
def get_cascade_module(): return SimpleNamespace(merge_state_in_place=lambda *args:seen.append(args))
v=torch.zeros(3,1,128,dtype=torch.bfloat16); s=torch.zeros(3,1,dtype=torch.bfloat16)
mask=torch.tensor([True,False,False,True,True,False])[::2]
assert merge_state_in_place(v,s,v,s,mask) is None
assert seen[-1][1].dtype==torch.float32 and seen[-1][1].data_ptr()!=s.data_ptr()
raw=ctypes.string_at(mask.data_ptr(),mask.numel())
print('cascade view',mask.tolist(),'raw',list(raw),'converted S aliases BF16?',seen[-1][1].data_ptr()==s.data_ptr())
assert list(raw)==[1,0,0]
defs(ref/'flash-attention',fa,'flash_attn/cute/interface.py',{'BwdConfig','_tile_size_bwd_sm90'})
for qrows in [128,160,192,240,256,257]:
    cfg=_tile_size_bwd_sm90(128,128,False,False,qrows)
    print('SM90 sparse Q',qrows,'m=',cfg.m_block_size,'factor',qrows//cfg.m_block_size,'size-match',qrows%cfg.m_block_size==0)
athroot=Path.home()/'athanor'; pre='athanor/profiler/'
for f in ['after_final','after_deep_sass']:
    obj=json.loads(src(athroot,ath,pre+'selftest/'+f+'.json'))
    print(f,[(a['id'],a['observed']['tensor_pct'],a['observed']['tflops'],a['observed']['dur_ns']) for a in obj['results'] if a['id'][0] in 'CG'])
with tempfile.TemporaryDirectory(dir=d) as sd:
    sdir=Path(sd); script=sdir/'compare.py'; script.write_text(src(athroot,ath,pre+'compare.py'))
    for (b,a,label) in [
        ({'gbps':250},{'gbps':275,'correct':'0/0'},'EFFECTIVE'),
        ({'gbps':0},{'gbps':1,'correct':'0/0'},'REGRESSION'),
        ({'gbps':250},{'gbps':275,'correct':'0/1'},'INVALID'),
        ({'gbps':100},{'gbps':101,'correct':'1/1'},'NEUTRAL')]:
        before,after=sdir/'before.json',sdir/'after.json'
        before.write_text(json.dumps({'bench':b,'speed_of_light':{'dur_ns':80}})); after.write_text(json.dumps({'bench':a,'speed_of_light':{'dur_ns':92}}))
        out=subprocess.check_output([sys.executable,str(script),str(before),str(after)],text=True)
        verdict=next(x for x in out.splitlines() if x.startswith('VERDICT'))
        assert label in verdict
        print(verdict)

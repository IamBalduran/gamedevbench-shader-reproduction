"""Publish a rank-32 half-step adapter and verify its effective linear updates in FP64."""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import shutil
import torch
from safetensors.torch import load_file,save_file

def sha(path):
    with path.open("rb") as f:
        import hashlib
        return hashlib.file_digest(f,"sha256").hexdigest()


def dump(path,v):
    path.write_text(json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False)+"\n",encoding="utf8")


def run(parent,raw,dest):
    torch.set_num_threads(6)
    read=lambda p:json.loads(p.read_bytes())
    rawrec=read(raw/"training-complete.json")
    parent_sha=sha(parent/"adapter_model.safetensors")
    assert parent_sha=="071757e4a896512fc184043822b4d2760ef38dc71eb47ceeecfc03e1f32488bb"
    assert sha(raw/"adapter/adapter_model.safetensors")==rawrec["adapter_sha256"]
    old=load_file(str(parent/"adapter_model.safetensors"))
    full=load_file(str(raw/"adapter/adapter_model.safetensors"))
    assert old.keys()==full.keys()
    result={};per_layer=[];parent_sq=raw_sq=deployed_sq=0.
    rng=torch.Generator().manual_seed(2711)
    for key in sorted(old):
        if ".lora_A." not in key:continue
        bname=key.replace(".lora_A.",".lora_B.")
        A,B,C=old[key],old[bname],full[bname]
        assert A.shape[0]==B.shape[1]==32 and A.dtype==B.dtype==C.dtype==torch.float32
        assert torch.equal(full[key],A)
        D=B+(C-B)*0.5
        assert torch.isfinite(D).all()
        result[key]=A;result[bname]=D
        delta=C.double()-B.double();half=D.double()-B.double()
        err=half-delta*0.5
        assert torch.linalg.vector_norm(delta)>0
        parent_sq+=float(B.double().square().sum())
        raw_sq+=float(delta.square().sum())
        deployed_sq+=float(half.square().sum())
        # Bound the unmaterialized full-matrix Frobenius residual by ||error_B||_F ||A||_F.
        full_err_bound=float(torch.linalg.vector_norm(err)*torch.linalg.vector_norm(A.double()))
        x=torch.randn((A.shape[1],4),dtype=torch.float64,generator=rng)
        projected=A.double()@x
        action=delta@projected;half_action=half@projected
        per_layer.append(dict(layer=key.split(".lora_A.")[0],max_B_midpoint_error=err.abs().max().item(),
                              half_to_raw_B_delta_norm=(torch.linalg.vector_norm(half)/torch.linalg.vector_norm(delta)).item(),
                              effective_delta_frobenius_abs_error_bound=full_err_bound,
                              probed_action_relative_error=(torch.linalg.vector_norm(half_action-.5*action)/torch.linalg.vector_norm(action)).item()))
    assert result.keys()==old.keys() and len(per_layer)>0
    dest.mkdir(parents=True,exist_ok=True);folder=dest/"adapter";folder.mkdir(exist_ok=True)
    save_file(result,str(folder/"adapter_model.safetensors"),metadata={"format":"pt"})
    shutil.copyfile(raw/"adapter/adapter_config.json",folder/"adapter_config.json")
    stored=load_file(str(folder/"adapter_model.safetensors"))
    assert all(torch.equal(t,stored[k]) for k,t in result.items())
    metadata=dict(method="B_deploy = B_parent + 0.5 * (B_raw - B_parent), floating-point FP32; A frozen",
                  raw_adapter_sha256=rawrec["adapter_sha256"],parent_adapter_sha256=parent_sha,
                  adapter_sha256=sha(folder/"adapter_model.safetensors"),layer_count=len(per_layer),all_A_bit_identical=True,
                  max_B_midpoint_error=max(v["max_B_midpoint_error"] for v in per_layer),
                  max_probed_action_relative_error=max(v["probed_action_relative_error"] for v in per_layer),
                  relative_B_movement_from_R1={"raw":(raw_sq/parent_sq)**0.5,"r3":(deployed_sq/parent_sq)**0.5},
                  trainable_B_parameters=sum(v.numel() for k,v in old.items() if ".lora_B." in k),layers=per_layer)
    dump(dest/"export.json",metadata)
    protocol={**read(raw/"protocol.json"),"deployment":{"method":metadata["method"],"raw_adapter_sha256":rawrec["adapter_sha256"],
              "raw_protocol_sha256":rawrec["protocol_sha256"],"export_sha256":sha(dest/"export.json")}}
    dump(dest/"protocol.json",protocol)
    protocol_hash=sha256(json.dumps(protocol,ensure_ascii=False,separators=(",",":"),sort_keys=True).encode()).hexdigest()
    dump(dest/"training-complete.json",{**rawrec,"protocol_sha256":protocol_hash,"adapter_sha256":metadata["adapter_sha256"],
         "adapter_config_sha256":sha(folder/"adapter_config.json"),"derived_from_raw":rawrec["adapter_sha256"]})
    print(json.dumps({k:v for k,v in metadata.items() if k!="layers"}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("parent","raw","dest"):p.add_argument("--"+k,type=Path,required=True)
    args=p.parse_args();run(args.parent,args.raw,args.dest)

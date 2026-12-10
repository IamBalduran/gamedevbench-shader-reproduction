"""Offline, single-GPU LoRA SFT for the frozen Qwen2.5-Coder-7B-Instruct checkpoint."""
import argparse
from contextlib import contextmanager, nullcontext
import hashlib
from importlib.metadata import version
import json
import math
import os
from pathlib import Path
import random
import time

import numpy as np
import torch
from torch.nn import functional as F

HERE = Path(__file__).resolve().parent
MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"
REVISION = "c03e6d358207e414f1eca0bb1891e29f1db0e242"
PAD, EOS, VOCAB = 151643, 151645, 152064
MODULES = {"q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"}
WEIGHTS = {
    "model-00001-of-00004.safetensors": "0b6f069918b07c064cbba8ae4f00f529aa9bbf84b7cdfcb7fc2694a40f6aa8ef",
    "model-00002-of-00004.safetensors": "c3d46733e7aa054ea7b063fbccd0a5a08446e7bd1814bef26936c5aa1331da62",
    "model-00003-of-00004.safetensors": "9fe45dacee087385b3d2d6dd27a7413a8a56d95f145772facc148fa86fc73446",
    "model-00004-of-00004.safetensors": "5aa6e5cbe642377fd441fb4e60e83cca96b2bcd9820e245b9ea06d94653f17f2",
    "model.safetensors.index.json": "998a078123ffc97763690de7f2a677eb89168af5eaf8a5e12e6bc24d18e25bdb",
    "config.json": "c0242402ad6a13b331ea320feea8c7e3776ffb7a4eff0757b9cd667e116d9a28",
}


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(4*1024*1024), b""):
            h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def atomic(path, writer):
    tmp = path.with_name(path.name+".tmp")
    with tmp.open("wb") as f:
        writer(f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def put_json(path, obj):
    atomic(path, lambda f: f.write((canonical(obj)+"\n").encode()))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def settings(path, overrides):
    cfg = read(path)
    expected = set(read(HERE/"config.json"))
    require(set(cfg) == expected, "Unexpected or missing configuration keys")
    for option in overrides:
        key, sep, val = option.partition("=")
        require(sep and key in cfg, "Use --set config_key=JSON_value")
        cfg[key] = json.loads(val)
    require((cfg["model"],cfg["revision"]) == (MODEL,REVISION), "Wrong base checkpoint")
    for key in ("epochs","rank","alpha","effective_batch_rows","microbatch_token_budget","max_sequence_length","checkpoint_every_steps"):
        require(type(cfg[key]) is int and cfg[key]>0, "Invalid positive integer: "+key)
    require(type(cfg["seed"]) is int and 0<=cfg["seed"]<2**32, "Invalid seed")
    for key in ("dropout","warmup_fraction"):
        require(0<=cfg[key]<1, "Invalid fraction: "+key)
    require(0<=cfg["min_lr_fraction"]<=1, "Invalid minimum LR")
    for key in ("learning_rate","adam_epsilon","clip_norm"):
        require(math.isfinite(cfg[key]) and cfg[key]>0, "Invalid positive number: "+key)
    require(math.isfinite(cfg["weight_decay"]) and cfg["weight_decay"]>=0, "Invalid weight decay")
    require(len(cfg["betas"])==2 and all(0<b<1 for b in cfg["betas"]), "Invalid Adam betas")
    mods = cfg["target_modules"]
    require(isinstance(mods,list) and 0<len(mods)==len(set(mods)) and set(mods)<=MODULES, "Invalid target modules")
    return cfg


class Corpus:
    def __init__(self, ids, labels, offsets, limit, vocab=VOCAB, eos=EOS):
        require(ids.ndim==labels.ndim==offsets.ndim==1 and ids.shape==labels.shape, "Invalid token arrays")
        require(ids.dtype==labels.dtype==np.int32 and offsets.dtype==np.int64, "Token array dtype mismatch")
        require(len(offsets)>1 and offsets[0]==0 and offsets[-1]==len(ids), "Invalid offsets")
        self.lengths = np.diff(offsets)
        require(np.all(self.lengths>=2) and max(self.lengths)<=limit, "Empty row or input exceeds maximum length; no truncation")
        require(0<=ids.min() and ids.max()<vocab, "Invalid vocabulary ID")
        keep = labels!=-100
        require(np.all(labels[keep]==ids[keep]), "Supervised token differs from input")
        require(np.all(labels[offsets[:-1]]==-100) and np.all(labels[offsets[1:]-1]==eos), "Bad prompt mask or target EOS")
        self.counts = np.add.reduceat(keep.astype(np.int32), offsets[:-1], dtype=np.int64)
        require(np.all(self.counts>=2), "Missing supervised answer content")
        self.ids, self.labels, self.offsets = ids, labels, offsets

    @classmethod
    def load(cls, directory, limit):
        path = directory/"train.npz"
        manifest = read(directory/"manifest.json")
        require((manifest["model"],manifest["revision"],manifest["split"])==(MODEL,REVISION,"train"),
                "Data belongs to another model or split")
        require((manifest["pad_token_id"],manifest["eos_token_id"],manifest["ignore_index"],manifest["truncations"])
                ==(PAD,EOS,-100,0), "Unexpected tokenizer, label, or truncation policy")
        require(digest(directory/"train-ids.jsonl")==manifest["train_ids_sha256"], "Training row inventory digest mismatch")
        for name in ("smoke9","validation180"):
            overlap=manifest["holdout_overlaps"][name]
            require({"id","task_id","family","source_group","prompt_sha256","code_sha256","normalized_code_sha256"}==set(overlap)
                    and all(count==0 for count in overlap.values()), "Data overlaps a held-out split: "+name)
        require(digest(path)==manifest["train_npz_sha256"], "Training array digest mismatch")
        with np.load(path, allow_pickle=False) as data:
            corpus = cls(data["input_ids"], data["labels"], data["offsets"], limit)
        require((manifest["rows"],manifest["input_tokens"],manifest["supervised_tokens"])
                ==(len(corpus.lengths),len(corpus.ids),int(corpus.counts.sum())), "Manifest counts differ from the training arrays")
        return corpus, manifest

    def batch(self, group, device, pad=PAD):
        size = max(self.lengths[i] for i in group)
        tokens = np.full((len(group),size), pad, dtype=np.int64)
        labels = np.full(tokens.shape, -100, dtype=np.int64)
        mask = np.zeros(tokens.shape, dtype=np.int64)
        for j,i in enumerate(group):
            lo,hi = self.offsets[i:i+2]
            tokens[j,:hi-lo], labels[j,:hi-lo] = self.ids[lo:hi], self.labels[lo:hi]
            mask[j,:hi-lo] = 1
        return tuple(torch.from_numpy(a).to(device) for a in (tokens,labels,mask))


def schedule(corpus,cfg):
    # Randomize complete updates across topics. Sorting only inside an update
    # reduces padding without grouping the optimizer's examples by length.
    updates = []
    for epoch in range(cfg["epochs"]):
        order=list(range(len(corpus.lengths)))
        random.Random(cfg["seed"]+epoch).shuffle(order)
        for start in range(0,len(order),cfg["effective_batch_rows"]):
            group=order[start:start+cfg["effective_batch_rows"]]
            current=[]
            micros=[]
            for i in sorted(group,key=lambda x:corpus.lengths[x]):
                if current and (len(current)+1)*corpus.lengths[i]>cfg["microbatch_token_budget"]:
                    micros.append(current)
                    current=[]
                current.append(i)
            updates.append((epoch+1,micros+[current]))
    return updates


def lr_for(step,total,cfg):
    warmup = math.ceil(total*cfg["warmup_fraction"])
    if step<=warmup:
        return cfg["learning_rate"]*step/warmup
    # With no warmup, start the cosine at its peak on step one.
    phase = (step-max(warmup,1))/max(total-max(warmup,1),1)
    factor = cfg["min_lr_fraction"] + (1-cfg["min_lr_fraction"])*(1+math.cos(math.pi*phase))/2
    return cfg["learning_rate"]*factor


def amp(device):
    return torch.autocast("cuda",dtype=torch.bfloat16) if device.type=="cuda" else nullcontext()


def loss_sum(model, batch, device, long_sample=False):
    from torch.utils.checkpoint import checkpoint
    tokens,labels,mask=batch
    core=model.get_base_model()
    targets=labels[:,1:]
    keep=targets.ne(-100)
    with amp(device):
        hidden=core.model(input_ids=tokens,attention_mask=mask,use_cache=False).last_hidden_state[:,:-1][keep]
        target=targets[keep]
        def project(h,y):
            return F.cross_entropy(core.get_output_embeddings()(h).float(),y,reduction="sum")
        if not long_sample:
            return project(hidden,target)
        return sum(checkpoint(project,h,y,use_reentrant=False) for h,y in zip(hidden.split(512),target.split(512)))


def update(model,optimizer,corpus,cfg,micros,step,total,device,pad=PAD):
    ids=[i for micro in micros for i in micro]
    labeled=int(corpus.counts[ids].sum())
    lr=lr_for(step,total,cfg)
    for group in optimizer.param_groups:
        group["lr"]=lr
    optimizer.zero_grad(set_to_none=True)
    value=torch.zeros((),device=device)
    core=model.get_base_model().model
    for micro in micros:
        long_sample=max(corpus.lengths[i] for i in micro)>cfg["microbatch_token_budget"]
        if core.is_gradient_checkpointing!=long_sample:
            if long_sample:
                core.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant":False})
            else:
                core.gradient_checkpointing_disable()
        objective=loss_sum(model,corpus.batch(micro,device,pad),device,long_sample)/labeled
        objective.backward()
        value+=objective.detach()
    trainable=optimizer.param_groups[0]["params"]
    require(all(p.grad is not None for p in trainable) and
            all(p.grad is None for name,p in model.named_parameters() if ".lora_A." in name), "Unexpected LoRA gradient")
    grad=torch.nn.utils.clip_grad_norm_(optimizer.param_groups[0]["params"],cfg["clip_norm"],error_if_nonfinite=True)
    nll=float(value)
    require(math.isfinite(nll), "Nonfinite loss")
    optimizer.step()
    return dict(step=step,rows=len(ids),input_tokens=int(corpus.lengths[ids].sum()),supervised_tokens=labeled,
                nll=nll,grad_norm=float(grad),lr=lr,microbatches=len(micros),B_factors_with_gradient=len(trainable),A_factors_with_gradient=0)


def init_adapter(base,cfg):
    from peft import LoraConfig, get_peft_model
    base.config.use_cache=False
    adapter=LoraConfig(task_type="CAUSAL_LM",r=cfg["rank"],lora_alpha=cfg["alpha"],lora_dropout=cfg["dropout"],
                       target_modules=cfg["target_modules"],bias="none",revision=cfg["revision"])
    model=get_peft_model(base,adapter)
    model.peft_config["default"].base_model_name_or_path=MODEL
    model.peft_config["default"].revision=REVISION
    params={n:p for n,p in model.named_parameters() if p.requires_grad}
    require(params and all("lora_" in n and p.dtype==torch.float32 for n,p in params.items()), "Only FP32 LoRA is trainable")
    return model,params


@torch.no_grad()
def verify_loss(model,corpus,device,pad):
    model.eval()
    group=np.argsort(corpus.lengths)[:2].tolist()
    batch=corpus.batch(group,device,pad)
    with amp(device):
        full=model(input_ids=batch[0],labels=batch[1],attention_mask=batch[2],use_cache=False).loss.item()
    sparse=loss_sum(model,batch,device).item()/int(corpus.counts[group].sum())
    model.train()
    require(math.isfinite(full) and abs(full-sparse)<0.01, f"Assistant loss differs from native masked loss: {full} / {sparse}")
    return dict(full=full,supervised_only=sparse,supervised_tokens=int(corpus.counts[group].sum()))


def checkpoint(out,protocol_sha,params,optimizer,history,device):
    # Alternate slots, publishing a new pointer only after a full flushed file.
    previous=read(out/"latest.json") if (out/"latest.json").exists() else {"slot":1}
    slot=1-previous["slot"]
    path=out/f"resume-{slot}.pt"
    state=dict(protocol_sha256=protocol_sha,step=len(history),history=history,
               params={n:p.detach().cpu() for n,p in params.items()},optimizer=optimizer.state_dict(),
               cpu_rng=torch.get_rng_state(),gpu_rng=torch.cuda.get_rng_state(device) if device.type=="cuda" else None)
    atomic(path,lambda f:torch.save(state,f))
    put_json(out/"latest.json",dict(slot=slot,step=len(history),sha256=digest(path)))


def restore(out,protocol_sha,params,optimizer,device):
    if not (out/"latest.json").exists():
        return []
    pointer=read(out/"latest.json")
    require(pointer["slot"] in (0,1), "Invalid checkpoint pointer")
    path=out/f"resume-{pointer['slot']}.pt"
    require(digest(path)==pointer["sha256"], "Checkpoint digest mismatch")
    state=torch.load(path,map_location="cpu",weights_only=True)
    require(state["protocol_sha256"]==protocol_sha and state["step"]==pointer["step"]==len(state["history"]),
            "Checkpoint differs from training protocol")
    require(state["params"].keys()==params.keys(), "Adapter configuration differs")
    with torch.no_grad():
        for n,p in params.items():
            p.copy_(state["params"][n])
    optimizer.load_state_dict(state["optimizer"])
    torch.set_rng_state(state["cpu_rng"])
    if device.type=="cuda":
        torch.cuda.set_rng_state(state["gpu_rng"],device)
    return state["history"]


def verify_export(model,folder):
    from peft import get_peft_model_state_dict
    from safetensors.torch import load_file
    state=load_file(str(folder/"adapter_model.safetensors"))
    wanted=get_peft_model_state_dict(model,save_embedding_layers=False)
    require(state.keys()==wanted.keys() and all(torch.equal(t,wanted[n].detach().cpu()) for n,t in state.items()),
            "Exported adapter differs from trained parameters")
    require(any(t.count_nonzero().item() for n,t in state.items() if "lora_B" in n), "Adapter has no learned update")
    return dict(adapter_sha256=digest(folder/"adapter_model.safetensors"),adapter_config_sha256=digest(folder/"adapter_config.json"))


@contextmanager
def training_lock(out):
    with (out/"run.lock").open("a+b") as f:
        if os.name=="nt":
            import msvcrt
            if f.seek(0,os.SEEK_END)==0:
                f.write(b"0")
                f.flush()
            f.seek(0)
            msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
        else:
            import fcntl
            fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        yield



def start_from_parent(base, cfg, folder):
    from peft import PeftModel, get_peft_model_state_dict
    from safetensors.torch import load_file
    base.config.use_cache = False
    model = PeftModel.from_pretrained(base, folder, is_trainable=True)
    pc = model.peft_config["default"]
    require((pc.r,pc.lora_alpha,pc.lora_dropout,set(pc.target_modules),pc.bias)==
            (cfg["rank"],cfg["alpha"],cfg["dropout"],set(cfg["target_modules"]),"none"), "LoRA structure mismatch")
    pc.revision = REVISION
    pc.base_model_name_or_path = MODEL
    params = {n:p for n,p in model.named_parameters() if p.requires_grad}
    require(params and all("lora_" in n and p.dtype==torch.float32 for n,p in params.items()), "Trainable precision mismatch")
    parent = load_file(str(folder/"adapter_model.safetensors"))
    state = get_peft_model_state_dict(model,save_embedding_layers=False)
    require(set(state)==set(parent) and all(torch.equal(t.detach().cpu(),parent[n]) for n,t in state.items()),
            "Starting adapter differs from the first-round export")
    for n,p in model.named_parameters():
        if ".lora_A." in n:
            p.requires_grad_(False)
    params={n:p for n,p in model.named_parameters() if p.requires_grad}
    require(params and all(".lora_B." in n for n in params), "Only LoRA B factors may update")
    model.train()
    return model, params


def run(args,cfg):
    corpus,manifest=Corpus.load(args.data,cfg["max_sequence_length"])
    require(args.parent is not None, "Explicit warm-start parent required")
    parent = args.parent.resolve()
    require(digest(parent/"adapter_model.safetensors")=="071757e4a896512fc184043822b4d2760ef38dc71eb47ceeecfc03e1f32488bb" and
            digest(parent/"adapter_config.json")=="97cf3985e1d15321b07faf84936c658576bda4c129e0d02370f4ed93cf8795e1", "Wrong starting adapter")
    require(manifest["train_jsonl_sha256"]=="dbc7791254abbb411629b520006c0021a6f9877f1c115da60f9331f9d728f051" and manifest["rows"]==512, "Wrong pilot data")
    plan=schedule(corpus,cfg)
    summary=dict(rows=len(corpus.lengths),max_sequence_length=int(max(corpus.lengths)),
                 input_tokens_per_epoch=len(corpus.ids),supervised_tokens_per_epoch=int(corpus.counts.sum()),
                 epochs=cfg["epochs"],updates=len(plan),microbatches=sum(len(g) for _,g in plan))
    if args.base:
        for name,sha in WEIGHTS.items():
            require(digest(args.base/name)==sha, "Unexpected base checkpoint file: "+name)
        require(not (args.base/"adapter_config.json").exists(), "Base path contains an adapter")
    if args.check:
        print(canonical(dict(data=summary,verified_base=args.base is not None,config=cfg)))
        return
    require(args.base is not None and args.out is not None, "Training requires --base and --out")
    require(torch.cuda.is_available() and torch.cuda.is_bf16_supported(), "BF16-capable CUDA device required")
    out=args.out
    out.mkdir(parents=True,exist_ok=True)
    with training_lock(out):
        device=torch.device("cuda:0")
        runtime=dict(torch=str(torch.__version__),transformers=version("transformers"),peft=version("peft"),
                     cuda=torch.version.cuda,gpu=torch.cuda.get_device_name(device))
        protocol=dict(config=cfg,runtime=runtime,optimizer_initialization="fresh",trainable="LoRA B only; R1 A factors frozen",
                      parent_adapter_sha256="071757e4a896512fc184043822b4d2760ef38dc71eb47ceeecfc03e1f32488bb",parent_config_sha256="97cf3985e1d15321b07faf84936c658576bda4c129e0d02370f4ed93cf8795e1",train_npz_sha256=manifest["train_npz_sha256"],
                      data_manifest_sha256=digest(args.data/"manifest.json"),script_sha256=digest(Path(__file__)),base_files=WEIGHTS,
                      data=summary,precision="BF16 frozen base, FP32 adapters with BF16 autocast",loss="final assistant tokens and EOS")
        ph=hashlib.sha256(canonical(protocol).encode()).hexdigest()
        if (out/"protocol.json").exists():
            require(read(out/"protocol.json")==protocol, "Existing run has a different protocol; use a separate output directory")
        else:
            require(not any(p.name!="run.lock" for p in out.iterdir()), "Output directory already contains an unrelated run")
            put_json(out/"protocol.json",protocol)
        final=out/"training-complete.json"
        if final.is_file():
            recorded=read(final)
            require(recorded["protocol_sha256"]==ph and digest(out/"adapter/adapter_model.safetensors")==recorded["adapter_sha256"]
                    and digest(out/"adapter/adapter_config.json")==recorded["adapter_config_sha256"], "Completed adapter failed verification")
            print(canonical(recorded),flush=True)
            return
        torch.manual_seed(cfg["seed"])
        torch.cuda.manual_seed_all(cfg["seed"])
        from transformers import Qwen2ForCausalLM
        major=int(version("transformers").split(".")[0])
        kwargs={"dtype" if major>=5 else "torch_dtype":torch.bfloat16}
        if major>=5:
            kwargs["use_kernels"]=False
        base,info=Qwen2ForCausalLM.from_pretrained(args.base,local_files_only=True,attn_implementation="sdpa",
                                                  device_map={"":"cuda:0"},output_loading_info=True,**kwargs)
        require(not any(info.get(k) for k in ("missing_keys","unexpected_keys","mismatched_keys","error_msgs","conversion_errors")),
                "Incomplete or unexpected weight load")
        require(all(p.dtype==torch.bfloat16 and p.is_cuda for p in base.parameters()), "Frozen weights must all be CUDA BF16")
        model,params=start_from_parent(base,cfg,parent)
        opt=torch.optim.AdamW(list(params.values()),lr=cfg["learning_rate"],betas=tuple(cfg["betas"]),eps=cfg["adam_epsilon"],
                              weight_decay=cfg["weight_decay"],fused=True)
        checked=verify_loss(model,corpus,device,PAD)
        history=restore(out,ph,params,opt,device)
        atomic(out/"metrics.jsonl",lambda f:f.write("".join(canonical(r)+"\n" for r in history).encode()))
        print(canonical(dict(phase="training",resume_step=len(history),data=summary,loss_equivalence=checked)),flush=True)
        for index in range(len(history),len(plan)):
            epoch,micros=plan[index]
            start=time.monotonic()
            stat=update(model,opt,corpus,cfg,micros,index+1,len(plan),device)
            stat.update(epoch=epoch,compute_seconds=round(time.monotonic()-start,4))
            history.append(stat)
            with (out/"metrics.jsonl").open("a",encoding="utf8") as log:
                log.write(canonical(stat)+"\n")
            done=stat["step"]
            if done==1 or done%cfg["checkpoint_every_steps"]==0 or done==len(plan):
                checkpoint(out,ph,params,opt,history,device)
            progress=dict(phase="training",total_steps=len(plan),**stat)
            put_json(out/"progress.json",progress)
            print(canonical(progress),flush=True)
        folder=out/"adapter"
        if not folder.exists():
            stage=out/"adapter.publishing"
            model.save_pretrained(stage,safe_serialization=True,save_embedding_layers=False)
            verify_export(model,stage)
            os.replace(stage,folder)
        checks=verify_export(model,folder)
        result=dict(protocol_sha256=ph,**checks,**summary,trainable_parameters=sum(p.numel() for p in params.values()),
                    precision=protocol["precision"],peak_allocated_bytes=torch.cuda.max_memory_allocated(device),
                    loss_equivalence=checked,train_compute_seconds=sum(r["compute_seconds"] for r in history),
                    final_step_training_nll=history[-1]["nll"],metrics_sha256=digest(out/"metrics.jsonl"))
        put_json(final,result)
        put_json(out/"progress.json",dict(phase="complete",total_steps=len(plan),**result))
        print(canonical(result),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config",type=Path,default=HERE/"config.json")
    p.add_argument("--set",action="append",default=[],metavar="KEY=JSON")
    p.add_argument("--parent",type=Path)
    p.add_argument("--base",type=Path)
    p.add_argument("--data",type=Path)
    p.add_argument("--out",type=Path)
    p.add_argument("--check",action="store_true",help="CPU data/config preflight; if --base is set, verify frozen weight hashes")
    p.add_argument("--self-test",action="store_true",help="Exercise actual loss, LoRA, optimizer and crash recovery on a tiny random CPU model")
    args=p.parse_args()
    cfg=settings(args.config,args.set)
    if args.self_test:
        from selftest import run_selftest
        run_selftest(cfg)
    elif args.data is None:
        p.error("--data is required")
    else:
        run(args,cfg)


if __name__=="__main__":
    main()

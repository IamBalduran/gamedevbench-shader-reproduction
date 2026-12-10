"""CPU-only regression check for the actual SFT loss, LoRA updates and resume path."""
import json
from pathlib import Path
import tempfile

import numpy as np
import torch
from transformers import Qwen2Config, Qwen2ForCausalLM

from train import Corpus, checkpoint, init_adapter, lr_for, restore, schedule, update, verify_export, verify_loss


def run_selftest(defaults):
    cfg=dict(defaults,rank=2,alpha=4,effective_batch_rows=3,microbatch_token_budget=10,
             learning_rate=0.005,epochs=1,max_sequence_length=32)
    torch.set_num_threads(1)
    device=torch.device("cpu")
    tok=[]
    labels=[]
    offsets=[0]
    for i,length in enumerate((8,9,12,6,13,8,9,11,7)):
        seq=[1]+[4+(j+i)%22 for j in range(length-2)]+[2]
        row=[-100]*3+seq[3:]
        if i%2==0:
            row[4]=-100
        tok.extend(seq)
        labels.extend(row)
        offsets.append(len(tok))
    corpus=Corpus(np.array(tok,np.int32),np.array(labels,np.int32),np.array(offsets,np.int64),32,32,2)
    plan=schedule(corpus,cfg)
    assert sorted(i for _,micro in plan for batch in micro for i in batch)==list(range(9))
    assert lr_for(10,320,defaults)==defaults["learning_rate"] and lr_for(320,320,defaults)==defaults["min_lr_fraction"]*defaults["learning_rate"]

    def fresh():
        torch.manual_seed(317)
        conf=Qwen2Config(vocab_size=32,hidden_size=32,intermediate_size=64,num_hidden_layers=1,
                         num_attention_heads=4,num_key_value_heads=2,pad_token_id=0,bos_token_id=1,
                         eos_token_id=2,tie_word_embeddings=False)
        model,params=init_adapter(Qwen2ForCausalLM(conf),cfg)
        opt=torch.optim.AdamW(list(params.values()),lr=cfg["learning_rate"],betas=tuple(cfg["betas"]),
                              eps=cfg["adam_epsilon"],weight_decay=cfg["weight_decay"])
        eq=verify_loss(model,corpus,device,0)
        return model,params,opt,eq

    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)
        ref,params,opt,losscheck=fresh()
        before={n:p.detach().clone() for n,p in params.items()}
        frozen_before={n:p.detach().clone() for n,p in ref.named_parameters() if not p.requires_grad}
        curve=[]
        for i,(_,micros) in enumerate(plan):
            curve.append(update(ref,opt,corpus,cfg,micros,i+1,len(plan),device,0))
            if i==0:
                checkpoint(out,"test-protocol",params,opt,curve.copy(),device)
        assert all(torch.equal(frozen_before[n],p) for n,p in ref.named_parameters() if not p.requires_grad)
        assert any(not torch.equal(before[n],params[n]) for n in before)
        resumed,p2,o2,_=fresh()
        try:
            restore(out,"different-protocol",p2,o2,device)
        except ValueError:
            pass
        else:
            raise AssertionError("Accepted incompatible checkpoint")
        history=restore(out,"test-protocol",p2,o2,device)
        for i in range(len(history),len(plan)):
            history.append(update(resumed,o2,corpus,cfg,plan[i][1],i+1,len(plan),device,0))
        assert history==curve and all(torch.equal(p,p2[n]) for n,p in params.items())
        assert sum(step["supervised_tokens"] for step in history)==int(corpus.counts.sum())
        assert sum(step["input_tokens"] for step in history)==len(tok)
        resumed.save_pretrained(out/"adapter",safe_serialization=True,save_embedding_layers=False)
        artifact=verify_export(resumed,out/"adapter")
        print(json.dumps(dict(test="CPU only, randomly initialized one-layer 32-dimensional Qwen2; no official weights",
                              rows=len(offsets)-1,input_tokens=len(tok),updates=len(plan),loss_check=losscheck,
                              bit_exact_resumed_weights=True,bit_exact_resumed_metrics=True,
                              changed_adapter=True,unchanged_base=True,long_row_checkpointing=True,
                              adapter_sha256=artifact["adapter_sha256"])))

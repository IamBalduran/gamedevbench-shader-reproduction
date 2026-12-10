"""Original round-two multi-turn repair encoding functions."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/"round1-balanced"))
import prepare as baseline

def ensure(ok, reason):
    if not ok:
        raise ValueError(reason)

def encode_turns(row, tokenizer):
    messages = row["messages"]
    roles = [m["role"] for m in messages]
    repair = row["record_type"] == "repair"
    expected = (["user","assistant","user","assistant"] if repair else ["user","assistant"])
    ensure(roles == expected or roles == ["system",*expected], f"Unexpected conversation roles in {row['id']}")
    for m in messages:
        text = m["content"]
        ensure(isinstance(text,str) and text.strip(), f"Empty message in {row['id']}")
        ensure(not any(tag in text for tag in ("<|im_start|>","<|im_end|>","<|endoftext|>")), f"Turn delimiter in message: {row['id']}")
    # The pinned first-round routine also masks supplied starter manifest spans.
    # Reuse it for single-turn examples; multi-turn repairs require the full genuine history.
    if not repair:
        return baseline.encode(row,tokenizer)
    prefix = tokenizer.apply_chat_template(messages[:-1],tokenize=False,add_generation_prompt=True)
    full = tokenizer.apply_chat_template(messages,tokenize=False,add_generation_prompt=False)
    target = messages[-1]["content"]
    ensure(full==prefix+target+"<|im_end|>\n",f"Unexpected chat template in {row['id']}")
    before = tokenizer.backend_tokenizer.encode(prefix,add_special_tokens=False).ids
    all_ids = tokenizer.backend_tokenizer.encode(full,add_special_tokens=False).ids
    ensure(all_ids[:len(before)]==before and all_ids[-2:]==[baseline.EOS,198],f"Token boundary mismatch: {row['id']}")
    ids = all_ids[:-1]
    target_ids = ids[len(before):-1]
    ensure(tokenizer.decode(target_ids,skip_special_tokens=False,clean_up_tokenization_spaces=False)==target,
           f"Decoded repair differs: {row['id']}")
    ensure(target_ids and not set(target_ids) & {151643,151644,baseline.EOS},f"Invalid target IDs in {row['id']}")
    labels = [-100]*len(before)+ids[len(before):]
    masked = 0
    if "scene.json" in row.get("labels",{}).get("provided_files",[]):
        encoding = tokenizer.backend_tokenizer.encode(full,add_special_tokens=False)
        matches = list(baseline.GRAPH.finditer(target))
        ensure(len(matches)==1,f"Provided scene manifest in {row['id']}")
        lo,hi=(len(prefix)+i for i in matches[0].span(1))
        for index,(start,end) in enumerate(encoding.offsets[len(before):-2],len(before)):
            if start<hi and end>lo:
                labels[index]=-100
                masked+=1
        ensure(masked>0,f"Unmasked supplied scene in {row['id']}")
    return ids,labels,len(before),masked

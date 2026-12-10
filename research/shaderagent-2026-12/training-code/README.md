# 微调代码与输入复验

四套 `train.py`、`config.json` 和 `input-manifest.json` 分别取自实验实际打包的训练输入。两个第二轮分支分别从首轮适配器起步，第三轮也从首轮起步。包、脚本、配置和原始 token 数组的 SHA-256 见 [source-digests.json](source-digests.json)。第三轮另外保留了生成最终部署权重的 [export_half.py](round3-spec/export_half.py)。

| 实验目录 | 训练样本 | 参与计算损失的 token | 参数更新步数 | 峰值学习率 | 更新方式 |
|---|---:|---:|---:|---:|---|
| `round1-balanced` | 10,240 | 9,108,871 | 320 | 0.0001 | 从基座初始化 LoRA |
| `round2-pilot` | 1,600 | 1,143,556 | 50 | 0.00003 | 从首轮继续更新 LoRA |
| `round2-remix` | 1,600 | 1,143,556 | 50 | 0.00003 | 更换数据配比，其余预算与 pilot 相同 |
| `round3-spec` | 512 | 443,881 | 16 | 0.000015 | 锁定首轮 A 矩阵，只优化 B 矩阵；另导出保留 B 增量一半的版本 |

## 环境

实验使用 `Qwen/Qwen2.5-Coder-7B-Instruct` 的固定提交 `c03e6d358207e414f1eca0bb1891e29f1db0e242`。历史 GPU 环境为 PyTorch 2.8.0+cu128、CUDA 12.8、Transformers 5.26.0、PEFT 0.22.0、RTX PRO 6000 Blackwell。编码使用 tokenizers 0.23.3，脚本还需 NumPy、safetensors 和 accelerate。本次 CPU 检查使用 Python 3.12、PyTorch 2.8.0、NumPy 2.3.2、safetensors 0.8.0 与 accelerate 1.16.0。

基座权重使用 BF16，LoRA 参数使用 FP32，正式训练需要支持 BF16 的 CUDA 显卡。四个分支均使用 rank 32、alpha 64、dropout 0.05、每次更新 32 条数据、最大序列长 8,192，并训练一个 epoch。各自目录的 `config.json` 保存完整参数。

## 准备和核对输入

从[数据目录](../datasets/README.md)取得相应版本的 `train.jsonl`。第二、三轮的文件可以直接使用。首轮公开包保留了 10,184 条训练正文，另有 56 条只登记 ID、出处和校验信息。要精确重现首轮，用数据目录的恢复脚本与自己有权使用的补充行还原到 10,240 条。训练编码器会校验整个输入文件。

取得上述固定版本的[官方模型快照](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct/tree/c03e6d358207e414f1eca0bb1891e29f1db0e242)。下列示例以本目录为当前目录。将 `/data/...` 换成各自路径，编码目标使用尚未创建的目录。

```bash
python encode_release.py round3-spec --source /data/round3-spec/train.jsonl --snapshot /data/qwen-base --output /data/encoded-r3
```

脚本校验分词器、输入 ID、监督标签、样本边界和行序，逐项与训练包内的原始数组对照。已知错误答案、用户反馈和题目提供的场景信息按原规则遮罩，只在应生成的答案 token 上计算损失。输出包含 `train.npz`、`train-ids.jsonl` 和 `manifest.json`。其他轮次使用对应目录名运行同一命令。

## 训练与导出

```bash
python round1-balanced/train.py --self-test
python round1-balanced/train.py --data /data/encoded-r1 --base /data/qwen-base --out /data/run-r1
python round3-spec/train.py --check --data /data/encoded-r3 --parent /data/run-r1/adapter
python round3-spec/train.py --data /data/encoded-r3 --base /data/qwen-base --parent /data/run-r1/adapter --out /data/run-r3-raw
python round3-spec/export_half.py --parent /data/run-r1/adapter --raw /data/run-r3-raw --dest /data/run-r3-half
```

第二轮两组训练同样传入 `--parent`，并替换脚本与数据目录。三个续训程序都会验证首轮 `adapter_model.safetensors` 的 SHA-256 为 `071757e4a896512fc184043822b4d2760ef38dc71eb47ceeecfc03e1f32488bb`，也会验证配置的散列。精确复跑需持有匹配的首轮适配器。原训练器写出 `adapter/`、训练完成回执和协议；第三轮导出脚本读取整个原始输出目录。可直接取得的适配器见[权重清单](../finetuning/adapters.json)。

首轮的 `--self-test` 在 CPU 上用微型模型训练、保存、恢复及导出，已验证底座保持不变、适配器实际更新、恢复所得参数与指标逐位相同。本次发布沿用历史 GPU 训练回执。CPU 自检与 token 重建用于核查代码与数据，不会重新执行完整的 7B 训练。

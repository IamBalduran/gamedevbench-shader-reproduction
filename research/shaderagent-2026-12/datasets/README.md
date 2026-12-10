# 训练数据与版本复验

同一份首轮权重分别用于后续的配比对照与受限权重更新。表中每一行对应一次实际使用的数据快照，后续版本包含回放和重复使用的样本，四行不相加计算独立作品数。

| 版本 | 原训练条数 | 包内训练条数 | 另附验证条数 | GPU 样本预览 | Release 附件 |
|---|---:|---:|---:|---:|---|
| 首轮均衡训练 | 10,240 | 10,184 | 180 | 72 | `datasets-round1-balanced.zip` |
| 1,600 条原配比 | 1,600 | 1,600 | — | 40 | `datasets-round2-pilot.zip` |
| 1,600 条工程修复配比 | 1,600 | 1,600 | — | 56 | `datasets-round2-remix.zip` |
| 第三轮规格生成与工程回放 | 512 | 512 | — | 512 | `datasets-round3-spec.zip` |

四个 ZIP 随本仓库的 `shaderagent-research-2026-12-10` Release 发布。原始及分发 JSONL 的 SHA‑256、ZIP 的大小与 SHA‑256 均在[版本清单](release-index.json)中。首轮单独封存了 180 条验证数据。后续实验使用的回归题、迁移题和独立留出题在评估部分另行记录。

## 样本如何构建

- **首轮。** 531 条来自已经审查过的工程库，包括 376 条实现或补全题和 155 条修复题。来源有 GitHub 上的 GL Transitions、VIDVOX/ISF-Files、GPUImage 和 libretro，也包括 Shadertoy、Godot Shaders 的作品。部分题采用 Poly Haven 材质贴图。其余 9,709 条由团队编写 GLSL，包含 8,791 条完整片元、808 对顶点与片元程序、110 个多阶段程序。参考实现按两组输入或时间条件在 GPU 上执行，代码和画面参与去重。另选九个完整算法族，各取 20 条用于验证。
- **1,600 条配比对照。** 原配比含 640 条要求对照、400 条组合实现、320 条修复、160 条等效实现、80 条工程回放。第二组替换 248 个位置，其中 109 条是独立作品的完整片元修复，139 条来自 48 个项目自编多阶段图工程。两版各有 1,143,556 个监督 token 和 50 次更新。
- **第三轮。** 352 条首轮回放、112 条按规格直接写代码、48 条含实际执行反馈的修复，共 512 条。112 条中有 16 条为本轮全新设计的任务。训练前纠正 59 条题面中残留的接口要求。最终采用 443,881 个监督 token、16 次更新。各阶段只监督正确的最终回答及 EOS；在修复样本中，先前的错误回答向模型提供上下文。

## 下载和使用

在本仓库任意本地 checkout 中，可用以下命令下载四个附件。附件也可在 GitHub 的 Releases 页面中按文件名下载。

```shell
gh release download shaderagent-research-2026-12-10 --pattern "datasets-*.zip" --dir ./downloaded-datasets
```

每个 ZIP 的 `train.jsonl` 包含实际训练对话。每行有稳定 ID、工程或来源信息，以及按时间顺序排列的 `messages`。用户消息包含效果要求或诊断，最后一个助手消息给出完整的监督答案。多文件答案保留原始的阶段或文件标记。首轮包另含完整的 `validation.jsonl`。

解压后可直接打开 `gallery/index.html` 查看实测画面，`gallery/index.jsonl` 将图像与样本 ID、图像 SHA‑256 对应起来。早期三版附分层抽取的图例，第三轮附全部 512 个样本预览。对话保留训练时的原始元数据，其中指向完整工作区的部分场景、starter 和其余预览需在对应工程环境中使用。

## 来源边界与完整性

首轮有 56 条仅发布来源和指纹。46 条在原库内标记为非商业研究使用。2 条的原作者声明与引用工程的许可说明存在冲突。2 条使用 SideFX 工程专属资产。其余 6 条来自三个旧版移植任务，需要分别核对文件授权或履行相应的衍生分发条件。这些条目的位置、ID、行哈希、原工程地址或定位信息在 `sources-only.jsonl`。其余三套训练 JSONL 和首轮验证集与实际快照逐字节一致。分发包包含样本和来源声明，各原作保留自身许可，外部购买的原始资产包不在附件中。

在本目录运行 [verify_dataset.py](verify_dataset.py)，可同时验证附件哈希、每个成员的内容，以及每条训练数据的顺序和行哈希。脚本使用 Python 标准库。以下示例中 `ARCHIVE` 代表已下载的 ZIP 路径。

```shell
python verify_dataset.py ARCHIVE --index release-index.json
```

有权访问首轮原始 JSONL 行的研究者，可按原顺序恢复完整首轮训练文件。`authorized-rows.jsonl` 可包含匹配的 56 条原始行，或完整原始导出，需保留每行的原始字节与换行符。脚本在整文件哈希匹配后才会写入新文件。仅凭来源地址不能保证重建出与历史训练完全相同的提示、故障代码和答案。

```shell
python verify_dataset.py ARCHIVE --index release-index.json --supplement authorized-rows.jsonl --output restored-round1-train.jsonl
```

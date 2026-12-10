# ShaderAgent 题库与 GPU benchmark

244 道题来自 170 个有原始文件记录的案例。同一个工程可提供不同的题型。目录给出完整题意、宿主负责的工作、提交接口、评分规则、原始工程入口和源文件归档 SHA-256。另有 4 个仅有商品页面的候选案例，没有进入这 244 题。

| 题型 | 全部题目 | 参赛包和裁判包已含评测材料 |
| --- | ---: | ---: |
| [数值函数](questions/kernel/README.md) | 109 | 108 |
| [补全固定渲染阶段](questions/scene/README.md) | 61 | 4 |
| [从空图实现完整场景](questions/compose/README.md) | 59 | 4 |
| [专项工程](questions/workbench/README.md) | 3 | 3 |
| [原生函数开发题](questions/native-dev/README.md) | 8 | 0 |
| [原生函数迁移题](questions/native-test/README.md) | 4 | 1 |

数值函数按正常、边界、输入干预和保留输入分别计 20、20、30、30 分。渲染阶段题固定其余 pass；完整场景题要求提交阶段图和所有着色器，按多组时钟、画幅、交互及反馈历史评判最终输出。专项工程分别考查毛发多瓣散射、接触硬化软阴影和稀疏纹理驻留回退。原生函数题在原作宿主中只替换一个函数体，以相对中性实现的视觉误差恢复比例计分。各轨分别报告成绩。

## 获取及执行

在本次 GitHub Release 下载 `benchmark-participant.zip` 和 `benchmark-judge.zip`，解压到同一空目录。只向被测模型提供所选题的参赛文件。裁判包含数值参考、隐藏输入与视觉对照。在此目录使用 Python 3.11+、Node.js 22+、支持 WebGL 2 的 Chromium、NumPy 和 Pillow。毛发专项还需 ModernGL、glcontext 和 glslangValidator。原生函数使用 ANGLE Vulkan，需可用的 Vulkan GPU 驱动及浏览器支持。为稳定复现，请通过 `CHROME_PATH` 指定已安装 Chromium 的可执行文件。

以 `kernel/mitsuba-hair` 为例，把 `public/numeric/mitsuba-hair/solution.glsl` 放入 `answers/kernel/mitsuba-hair/`，按题意实现 `solve` 后运行

```sh
python -m pip install numpy pillow moderngl glcontext
python evaluate_ready.py answers --id kernel/mitsuba-hair --seed 20261210 --out scores
```

`scores/summary.json` 逐题区分已评分、未提交、输入错误及评分基础设施错误。每次使用空的评分目录。其余题型的答案在 `answers/<track>/<case>/` 下，阶段补全提交 `submission.glsl`，完整场景提交 `scene.json` 与引用的着色器，原生函数提交 `body.glsl`。毛发和软阴影专项提交 `answer.glsl`，驻留专项提交 `submission.glsl`。

2026-12-10 在 RTX 4090 Laptop GPU 上用已打包的裁判重放了全部 120 道可直接运行的题目。逐题提交参考实现，119 题得 100 分，虚拟纹理驻留得 99.9752 分，所有单项条件通过。同一道驻留题的起始实现得 6.0631 分。数值轨这次用每组 8 行输入，共 3,456 行；正式评测默认每组 128 行。这次重放验证工程交付和评分器，模型成绩另见微调结果。逐题结果见 [GPU 验证记录](portable-gpu-check.json)。

## 恢复原工程依赖

120 题的评测材料随包提供，124 题需要补充本地授权素材。数值题中只有血液 VAT 题需要原始纹理导出的采样夹具。按题目索引的“需补本地依赖”标记识别其他案例。在拥有原档的环境，下载本目录的 [restore.py](restore.py) 和 [restore-manifest.json](restore-manifest.json)，置于同一目录，在参赛包、裁判包解压后执行

```sh
python restore.py ORIGINAL_BENCHMARK EXTRACTED_BENCHMARK --verify-only
python restore.py ORIGINAL_BENCHMARK EXTRACTED_BENCHMARK
```

该步骤读取持有者的本地原档，按相对路径、大小与 SHA-256 核对后写入缺件。两个目录须互相独立。详细条目见 [机读题库](catalog.json) 和 [第三方署名](THIRD-PARTY.md)。

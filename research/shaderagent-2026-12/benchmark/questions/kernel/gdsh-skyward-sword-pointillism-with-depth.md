# 按景深调节笔触的印象派点彩后处理

`kernel/gdsh-skyward-sword-pointillism-with-depth` · 数值函数 · test

## 需要实现的行为

按亮度选颜料点并按深度混色。各输入分量均落在 [0,1]，向量按题内说明解码。候选按 max(R,G,B) 选最亮，亮度相等时保留最早的候选。中心色按 clamp(2AwDw,0,1) 向最亮色过渡。输出混合 RGB 与获胜索引除以 2。

## 宿主与输入

第 0 列 RGB 为中心色，W 为深度
第 1 列 RGB 为候选点一
第 2 列 RGB 为候选点二
第 3 列 RGB 为候选点三，W 为深度增益

## 提交接口

```text
vec4 solve(int row)
```

## 评分

正常、边界、输入干预和保留样本分别占 20%、20%、30%、30%。同一行四个浮点分量都在题面容差内才计对。

## 输入约束与工程细节

```json
{
  "atol": 0.0002,
  "rtol": 0.002,
  "inputs": "第 0 列 RGB 为中心色，W 为深度\n第 1 列 RGB 为候选点一\n第 2 列 RGB 为候选点二\n第 3 列 RGB 为候选点三，W 为深度增益"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/skyward-sword-pointillism-with-depth/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

# 噪声阈值内外焰及四邻域描边

`kernel/gdsh-cartoon-3d-fire` · 数值函数 · development

## 需要实现的行为

火焰噪声场的截止和分级。各输入分量均落在 [0,1]，向量按题内说明解码。截止值设为 .95Aw，阶数 K=2+floor(10Bx)。对 RGB 分别计算 floor(((n−截止)/(1−截止))·K)/K，保留低于零的结果。返回分级 RGB 和其中非负通道比例。

## 宿主与输入

第 0 列 RGB 为三个深度的噪声样本，W 为截止值比例
第 1 列 X 控制色阶数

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
  "inputs": "第 0 列 RGB 为三个深度的噪声样本，W 为截止值比例\n第 1 列 X 控制色阶数"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/cartoon-3d-fire/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

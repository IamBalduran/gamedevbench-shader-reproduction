# 深度与重建法线的掠射角稳健描边

`kernel/gdsh-high-quality-post-process-outline` · 数值函数 · development

## 需要实现的行为

掠射角调制的深度描边。各输入分量均落在 [0,1]，向量按题内说明解码。D 取四邻域相对中心的最大绝对差。掠射 F=(1−Y)^3，调制阈值为 (.01+.25Z)·(1+3W·F)。返回 D、F、阈值和大于阈值的边缘标志。

## 宿主与输入

第 0 列 四个邻点的线性深度
第 1 列 X 是中心深度，Y 为 N·V 正部，Z 为阈值，W 为掠射调制量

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
  "inputs": "第 0 列 四个邻点的线性深度\n第 1 列 X 是中心深度，Y 为 N·V 正部，Z 为阈值，W 为掠射调制量"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/high-quality-post-process-outline/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

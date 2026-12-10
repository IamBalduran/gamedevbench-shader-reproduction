# 由场景法线和深度决定屏幕积霜

`kernel/gdsh-screen-space-frost-with-volumetric-snow` · 数值函数 · calibration

## 需要实现的行为

体积雪密度阈值下的自适应切片前进。各输入分量均落在 [0,1]，向量按题内说明解码。位置从 .1By 开始，步长 s=.005+.08Bz。每次先检查是否达到最远深度，若密度≥Bx 记录命中并停止；否则前进 s·(1+Bx/max(密度,.01))。最多 4 次。输出最终位置、命中、命中密度和实查次数/4。

## 宿主与输入

第 0 列 四个按访问次序提供的密度值
第 1 列 X 为密度阈值，Y 为初始切片位置，Z 控制步长，W 为最远深度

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
  "inputs": "第 0 列 四个按访问次序提供的密度值\n第 1 列 X 为密度阈值，Y 为初始切片位置，Z 控制步长，W 为最远深度"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/screen-space-frost-with-volumetric-snow/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

# 四色印刷网角与套色叠加

`kernel/gdsh-canvas-item-halftone-shader` · 数值函数 · development

## 需要实现的行为

复现 Halftone Shader.tres 的 CMYK 四个独立基色采样/减色判定。每列的 RGB 是该墨版旋转/偏移后取到的源色，Alpha 为本墨版阈值。每色取 K=1−max(R,G,B)，C/M/Y 分别以 (1−对应色通道−K)/max(1−K,1e−7) 计算。黑版只用自己的 K。每版在墨量严格大于对应阈值时扣除其墨：白纸 R 减 C、G 减 M、B 减 Y，K 同时减三通道。保留负值，A 为四块墨版开启数。

## 宿主与输入

C0 青色版源采样及阈值
C1 品红版独立源采样及阈值
C2 黄色版独立源采样及阈值
C3 黑版独立源采样及阈值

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
  "inputs": "C0 青色版源采样及阈值\nC1 品红版独立源采样及阈值\nC2 黄色版独立源采样及阈值\nC3 黑版独立源采样及阈值"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/canvas-item-halftone-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

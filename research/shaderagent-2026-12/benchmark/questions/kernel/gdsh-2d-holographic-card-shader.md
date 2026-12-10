# 可倾斜卡牌的局部全息箔材质

`kernel/gdsh-2d-holographic-card-shader` · 数值函数 · calibration

## 需要实现的行为

取 card.gdshader 的烫箔色相选择与叠色阶段。色差 d 为基础 RGB 与箔色 RGB 的欧氏距离，阈值为 0.6·C1.a，羽化宽度为 0.015+0.4·C2.a。相似度为 1−smoothstep(阈值,阈值+宽度,d)。强度为相似度乘以 C0.a 和 C3.a。结果 RGB 为基础色和 2·C2.rgb·C3.rgb 按强度混合，A 输出该强度。输出保持浮点范围。

## 宿主与输入

C0 基础 RGB，A 为箔层强度
C1 箔色 RGB，A 为阈值编码
C2 彩虹渐变 RGB，A 为羽化编码
C3 噪声 RGB，A 为箔掩码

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
  "inputs": "C0 基础 RGB，A 为箔层强度\nC1 箔色 RGB，A 为阈值编码\nC2 彩虹渐变 RGB，A 为羽化编码\nC3 噪声 RGB，A 为箔掩码"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/2d-holographic-card-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

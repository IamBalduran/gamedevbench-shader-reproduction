# 无贴图的海面卡通泡沫网

`kernel/gdsh-wind-waker-water-no-textures-needed` · 数值函数 · test

## 需要实现的行为

无缝环泡的环面距离场。各输入分量均落在 [0,1]，向量按题内说明解码。按作者 circ 使用 wrap 距离 min(abs(U−C),1−abs(U−C))。半径 sqrt(.18Bx)，宽度 .002+.04By。返回二维最短距离、径向有向内距 (半径−距离) 和负的 smoothstep(0,宽度,内距)。

## 宿主与输入

第 0 列 XY 是水面 UV，ZW 是气泡中心
第 1 列 X 为半径平方比例，Y 为软边宽比例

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
  "inputs": "第 0 列 XY 是水面 UV，ZW 是气泡中心\n第 1 列 X 为半径平方比例，Y 为软边宽比例"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/wind-waker-water-no-textures-needed/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

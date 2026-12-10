# 程序彩窗的分片着色、铅条与法线边缘

`kernel/gdsh-procedural-stained-glass-shader` · 数值函数 · calibration

## 需要实现的行为

彩窗晶胞最近种点与铅条间距。各输入分量均落在 [0,1]，向量按题内说明解码。四个种点均在同一小块内。按欧氏距离升序求前两个，平局时选择编号较小者。间距差 g=d₂−d₁。铅条遮罩为 1−smoothstep(0,.01+.15Az,g)。返回最近编号/3、d₁、g 和铅条遮罩。

## 宿主与输入

第 0 列 XY 为单元内位置，Z 为铅条宽度比例
第 1 列 XY/ZW 为前两个相邻种点
第 2 列 XY/ZW 为后两个相邻种点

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
  "inputs": "第 0 列 XY 为单元内位置，Z 为铅条宽度比例\n第 1 列 XY/ZW 为前两个相邻种点\n第 2 列 XY/ZW 为后两个相邻种点"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/procedural-stained-glass-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

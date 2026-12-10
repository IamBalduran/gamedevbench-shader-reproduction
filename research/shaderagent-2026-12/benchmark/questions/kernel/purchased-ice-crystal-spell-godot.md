# 冰晶能量层的 RGB 错位、HDR 发光与交界淡化

`kernel/purchased-ice-crystal-spell-godot` · 数值函数 · calibration

## 需要实现的行为

周期纹理在 u=0,0.25,0.5,0.75 取四个能量值，中间线性插值。RGB 各在 u+(−1,0,1)·0.2C0.y 取样，乘 HDR 增益 (1+8C0.z) 及遮罩 C2.z。交界透明度=smoothstep(0,0.05+C0.w,10(C2.x−C2.y))。输出使用预乘透明度的 HDR RGB 和 A，禁止对高亮钳位到 1。

## 宿主与输入

C0 x 基准一维 UV、y 色散偏移编码、z 发光倍率、w 边界宽度编码；C1 四个周期采样点的能量；C2 x/y 为线性场景和片元深度（10m范围），z 能量遮罩。各输入分量均在 [0,1]，未列分量不用。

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
  "inputs": "C0 x 基准一维 UV、y 色散偏移编码、z 发光倍率、w 边界宽度编码；C1 四个周期采样点的能量；C2 x/y 为线性场景和片元深度（10m范围），z 能量遮罩。各输入分量均在 [0,1]，未列分量不用。"
}
```

## 原始工程

[已购迁移工程](https://github.com/SinerChen/shader-effects-handoff/tree/f93c88b916c0dde3a1dd4f3f56cf0068fa79d3f8/godot_projects/ice-crystal-spell-godot)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

# 雨滴层的屏幕折射与局部模糊

`kernel/gdsh-rain-on-glass-2` · 数值函数 · development

## 需要实现的行为

滚落水滴的有起降时序包络。各输入分量均落在 [0,1]，向量按题内说明解码。t=fract(Ax+Ay)，b=.05+.90Az，包络=smoothstep(0,b,t)·(1−smoothstep(b,1,t))。圆心=(.5,1−t)，半径=.04+.16Bz，用额外 .02 平滑边缘。返回 t、包络、圆核乘包络、包络·(1−Aw t)。

## 宿主与输入

第 0 列 X 为时间，Y 为随机相位，Z 为上升占比，W 为尾迹衰减
第 1 列 XY 为液滴坐标，Z 为核宽比例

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
  "inputs": "第 0 列 X 为时间，Y 为随机相位，Z 为上升占比，W 为尾迹衰减\n第 1 列 XY 为液滴坐标，Z 为核宽比例"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/rain-on-glass-2/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

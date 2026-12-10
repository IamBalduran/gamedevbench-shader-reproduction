# 原作工程 · Mitsuba 发丝方向散射与 PDF

`workbench/mitsuba-hair` · 专项工程 · development

## 需要实现的行为

平面方位回绕、鳞片倾角的纵向散射、R/TT/TRT 与均匀方位高阶余项、按三色能量及概率分别累积。

## 宿主与输入

原作 320 万段 B 样条的相机光线已求交，提供 9,237 个命中局部标架的方向、金发/棕发参数、光向、圆柱衰减和采样概率。参赛者只重建方向评估函数。

## 提交接口

```text
void hairValue(HairState v, vec3 wo, out vec3 value, out float pdf)
```

## 评分

7 个方向组各 36 条留出原生测量，每组 RGB 三通道与 PDF 各占 50%，扣除零实现自然通过率。

## 原始工程

[GitHub](https://github.com/mitsuba-renderer/mitsuba3/blob/aa01500f57770a4ef0b067693cae08b3e8a2ac73/src/bsdfs/hair.cpp)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

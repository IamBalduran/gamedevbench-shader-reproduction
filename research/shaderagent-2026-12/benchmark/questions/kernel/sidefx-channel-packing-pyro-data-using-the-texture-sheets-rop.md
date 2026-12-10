# Pyro 图集中法线、发光、透明度的通道解包

`kernel/sidefx-channel-packing-pyro-data-using-the-texture-sheets-rop` · 数值函数 · test

## 需要实现的行为

对两帧 packed RGBA 逐分量线性插值。还原原示例的特殊法线约定 x=2R−1、y=2G−1、z=sqrt(max(0,1−x²+y²))；此处保留源表达式的加号。渐变查找 u=clamp(B^(0.2+1.8C2.y),0.05,0.95)。给定本题分析用渐变亮度 u²，不启用彩色漫反射时用 5C2.z·u²，启用（C2.w≥0.5）时发光项为零。输出 x、z、发光项、透明度。

## 宿主与输入

C0 前帧 RGBA 火焰采样；C1 后帧 RGBA 火焰采样；C2 x 帧内相位，y 梯度指数参数，z 发光强度，w 为是否采样彩色漫反射。各输入分量均在 [0,1]，未列分量不用。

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
  "inputs": "C0 前帧 RGBA 火焰采样；C1 后帧 RGBA 火焰采样；C2 x 帧内相位，y 梯度指数参数，z 发光强度，w 为是否采样彩色漫反射。各输入分量均在 [0,1]，未列分量不用。"
}
```

## 原始工程

[SideFX](https://www.sidefx.com/tutorials/channel-packing-pyro-data-using-the-texture-sheets-rop/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

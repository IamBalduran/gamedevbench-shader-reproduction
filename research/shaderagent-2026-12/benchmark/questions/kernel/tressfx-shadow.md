# 发束内部的光程衰减与自阴影

`kernel/tressfx-shadow` · 数值函数 · test

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。距离坐标 q=max(x−y,0)/(.02+.18z)，层 j=min(3,floor(q+1e−5))，局部路程 f=clamp(q−j,0,1)。光学厚度 τ=4w·(前 j 层密度之和+f·第 j 层密度)。输出 (exp(−τ),τ/(1+τ),j/3,f)，穿透第四层之后厚度饱和。

## 宿主与输入

列 0：x 着色深度 y 首层深度 z 分层厚度因子 w 消光系数；列 1：四层头发的密度。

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
  "inputs": "列 0：x 着色深度 y 首层深度 z 分层厚度因子 w 消光系数；列 1：四层头发的密度。"
}
```

## 原始工程

[GitHub](https://github.com/GPUOpen-Effects/TressFX/blob/ba0bdacdfb964e38522fda812bf23169bc5fa603/src/Shaders/TressFXLighting.hlsl)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

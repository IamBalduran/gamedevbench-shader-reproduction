# 可预滤波的四矩可见性重建

`kernel/mjp-four-moment-shadow` · 数值函数 · test

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。重建四矩 Hamburger 遮挡上界。矩 mⱼ=.8mean(z^j)+.2/(j+1)，j=1..4，m₀=1。以 Hᵢⱼ=mᵢ₊ⱼ(i,j=0..2) 解 Hc=(1,q,q²)，q 为接收深度。若 |c₂|<1e−4，输出(1,m₁,m₂−m₁²,0)。否则 l≤h 为 c₂x²+c₁x+c₀=0 的实根。q≤l 时 shadow=0,区间 k=0；l<q≤h 时(u,v,b,k)=(q,l,0,1)；q>h 时为(l,q,1,2)。后两种 shadow=b+[uh−m₁(u+h)+m₂]/[(h−v)(q−l)]，该分母绝对值≤1e−6 时取 b。输出 (1−clamp(shadow,0,1),m₁,m₂−m₁²,k/2)。

## 宿主与输入

列 0：四个深度观测；列 1：x 接收器的深度。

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
  "inputs": "列 0：四个深度观测；列 1：x 接收器的深度。"
}
```

## 原始工程

[GitHub](https://therealmjp.github.io/posts/shadow-sample-update/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

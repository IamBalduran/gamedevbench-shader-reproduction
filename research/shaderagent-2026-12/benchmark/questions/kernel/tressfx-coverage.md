# 亚像素发丝边缘的连续覆盖率

`kernel/tressfx-coverage` · 数值函数 · test

## 需要实现的行为

输入纹素的所有分量均在 [0,1]。未提及的分量忽略。计算点到有限线段最近参数 t=clamp(dot(p−a,b−a)/max(|b−a|²,1e−8),0,1)，d 为距离。半宽 w=.3·col0.z，像素足迹 f=.01+.19·col1.z。输出 (t,d,w,clamp(.5+(w−d)/f,0,1))。零长度时 t=0。

## 宿主与输入

列 0：xy 屏幕线段起点，z 半宽系数；列 1：xy 终点，z 单像素足迹；列 2：xy 采样中心。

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
  "inputs": "列 0：xy 屏幕线段起点，z 半宽系数；列 1：xy 终点，z 单像素足迹；列 2：xy 采样中心。"
}
```

## 原始工程

[GitHub](https://github.com/GPUOpen-Effects/TressFX/blob/ba0bdacdfb964e38522fda812bf23169bc5fa603/src/Shaders/TressFXRendering.hlsl)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

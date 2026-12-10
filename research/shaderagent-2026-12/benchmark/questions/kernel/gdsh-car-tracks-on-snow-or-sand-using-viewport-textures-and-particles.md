# 把轮胎轨迹纹理同时写成地表颜色与凹陷

`kernel/gdsh-car-tracks-on-snow-or-sand-using-viewport-textures-and-particles` · 数值函数 · calibration

## 需要实现的行为

复现 car_tracks.tres 在同一 UV 对持久轮迹的颜色和高度响应。轮迹重着色为 1−(1−trail)·(1−trailColor)，乘以地面 albedo 和 groundModulate。顶点高度为 heightMap·ditchHeight·trail。输出 RGB 为地面色，A 为带符号的新高度。

## 宿主与输入

C0 地面 RGB，A 为动态视口轮迹红分量
C1 轮迹 RGB，A 为高度纹理红分量
C2 地面调色 RGB，A 编码沟深为 2A−1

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
  "inputs": "C0 地面 RGB，A 为动态视口轮迹红分量\nC1 轮迹 RGB，A 为高度纹理红分量\nC2 地面调色 RGB，A 编码沟深为 2A−1"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/car-tracks-on-snow-or-sand-using-viewport-textures-and-particles/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

# 二维视野遮挡和有限色阶的战争迷雾

`kernel/gdsh-2d-retro-dithered-lighting-fog-of-war` · 数值函数 · test

## 需要实现的行为

复现 retro_lighting.gdshader 的单光源可见度和 8×8 Bayer 分段。片元 F、灯 L、圆形障碍中心 O 取归一化坐标。障碍半径为 0.04+0.22·C1.z；当片元位于障碍外且点 O 到线段 F–L 的最近距离小于半径时光强为零。灯半径 0.15+1.15·C1.w，衰减为 (1−smoothstep(0.3r,r,|F−L|))·C2.w。合成 lit=clamp(0.05+衰减,0,1)^1.6。像素格 p=floor(64F/2)，B2(p)=fract(floor(p.x)/2+3floor(p.y)^2/4)，B4(p)=B2(p/2)/4+B2(p)，B8(p)=B4(p/2)/4+B4(p)。返回可见度、衰减、clamp(floor(6lit+B8)/6,0,1)、B8。

## 宿主与输入

C0.xy 片元，zw 灯位置
C1.xy 遮挡中心，zw 两个半径编码
C2.w 灯强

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
  "inputs": "C0.xy 片元，zw 灯位置\nC1.xy 遮挡中心，zw 两个半径编码\nC2.w 灯强"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/2d-retro-dithered-lighting-fog-of-war/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

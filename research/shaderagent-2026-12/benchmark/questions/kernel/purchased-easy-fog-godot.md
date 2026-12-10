# 雾片的深度交界、视角淡出与风噪声

`kernel/purchased-easy-fog-godot` · 数值函数 · calibration

## 需要实现的行为

near=0.1、far=100，线性眼深 z(d)=near·far/(far−d(far−near))。求软交界 s=smoothstep(0,0.1+4C0.z,z(scene)−z(card))，视角项 v=|dot(normalize(view),normalize(normal))|，任一方向长度<10⁻⁶时 v=0。以光学厚度 τ=3·遮罩·纹理密度·风场倍率求 A=s·v·(1−exp(−τ))。输出 (s,v,τ,A)。

## 宿主与输入

C0 x/y 为场景与雾卡的普通透视深度 [0,1]，z 软交界宽度参数，w 遮罩；C1 xyz 单位化前的视线编码（2x−1），w 为纹理密度；C2 xyz 单位化前的卡面法线编码（2x−1），w 为风场密度倍率。各输入分量均在 [0,1]，未列分量不用。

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
  "inputs": "C0 x/y 为场景与雾卡的普通透视深度 [0,1]，z 软交界宽度参数，w 遮罩；C1 xyz 单位化前的视线编码（2x−1），w 为纹理密度；C2 xyz 单位化前的卡面法线编码（2x−1），w 为风场密度倍率。各输入分量均在 [0,1]，未列分量不用。"
}
```

## 原始工程

[已购迁移工程](https://github.com/SinerChen/shader-effects-handoff/tree/f93c88b916c0dde3a1dd4f3f56cf0068fa79d3f8/godot_projects/easy-fog-godot)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

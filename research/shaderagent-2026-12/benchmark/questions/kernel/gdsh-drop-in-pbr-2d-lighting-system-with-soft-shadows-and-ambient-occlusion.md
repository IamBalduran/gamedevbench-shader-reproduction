# 二维 SDF 软阴影与局部 PBR 光照

`kernel/gdsh-drop-in-pbr-2d-lighting-system-with-soft-shadows-and-ambient-occlusion` · 数值函数 · calibration

## 需要实现的行为

实现 lighting.gdshader 在一个局部光源下的 SDF 接触软影更新。输入两个四元组是沿光线读取的八个有符号 SDF 距离，按给定顺序处理，解码 d=2x−1。取两轴屏幕缩放 s=0.5+C2.xy，初距 t=0.05+0.45C2.z，灯距 L=1+4C2.w，灯半径 R=0.1+1.2C3.x。每步 obs=max(obs,0.5−length(1/s)·dL/(2Rt))，起始 obs=0；若 obs>0.99 则停止，否则以 max(d·(0.4+C3.y),sx·(0.02+0.15C3.z)Rt/L) 推进 t，到达 L 停止。返回可见度 1−clamp(obs,0,1)、最终 t、已访问步数、首个非正距离所在序号（从 1 起，没有则 0）。

## 宿主与输入

C0 前四步 SDF 编码
C1 后四步 SDF 编码
C2 两轴缩放、初距与灯距编码
C3 灯半径、步长乘数、最小步长编码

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
  "inputs": "C0 前四步 SDF 编码\nC1 后四步 SDF 编码\nC2 两轴缩放、初距与灯距编码\nC3 灯半径、步长乘数、最小步长编码"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/drop-in-pbr-2d-lighting-system-with-soft-shadows-and-ambient-occlusion/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

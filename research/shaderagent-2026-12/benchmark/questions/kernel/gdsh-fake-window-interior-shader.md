# 建筑窗户的盒内交点与房间图集采样

`kernel/gdsh-fake-window-interior-shader` · 数值函数 · calibration

## 需要实现的行为

复现 Fake_Interior.shader 对贴图房间的箱内求交和投影校正。起点 (2UV−1,−1)，室内方向为 normalize(vec3(2C0.zw−1,0.2+C1.x))；方向近零分量替换为同符号 1e−5。取最小非负离开箱体的时间，得到命中点 P。令 f=0.15+0.7C1.y、D=1/(1−f)−1、z=clamp(0.5P.z+0.5,0,1)，透视插值 h=(1−1/(1+z/D))(D+1)。输出 0.5+0.5P.xy·mix(1,f,h)、命中时间、h。

## 宿主与输入

C0.xy 窗面 UV，zw 水平视向编码
C1.x 视线法向编码，y 远墙比例编码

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
  "inputs": "C0.xy 窗面 UV，zw 水平视向编码\nC1.x 视线法向编码，y 远墙比例编码"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/fake-window-interior-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

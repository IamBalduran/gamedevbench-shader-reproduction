# 有限包围体内的火焰步进与软交界

`kernel/gdsh-spatial-fire-raymarched` · 数值函数 · calibration

## 需要实现的行为

实现营火 raymarcher 的有序体积合成。C0 的四个分量是从近至远的密度；C1 给同一位置的密度噪声以在外焰 RGB (0.8,0.01,0) 与中焰 (1,0.625,0) 之间插值。再按 smoothstep(0.7,1,density·(1+15C2.y)) 混合到核心 (1,0.9,0.5)。每步长度 h=0.01+0.24C2.x，步进透明度 1−exp(−25·density·h)。按剩余透射率从前向后积累预乘 RGB 和 A，每一步开始时若 A>0.99 则停止。

## 宿主与输入

C0 四个体密度
C1 对应四个火焰色噪声值
C2.x 步长编码，y 核心增益编码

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
  "inputs": "C0 四个体密度\nC1 对应四个火焰色噪声值\nC2.x 步长编码，y 核心增益编码"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/spatial-fire-raymarched/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

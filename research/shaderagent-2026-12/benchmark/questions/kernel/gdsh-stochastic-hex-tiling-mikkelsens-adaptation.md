# 随机六角纹理采样与显式梯度保真

`kernel/gdsh-stochastic-hex-tiling-mikkelsens-adaptation` · 数值函数 · development

## 需要实现的行为

随机六边形拼贴的三角格重心坐标。各输入分量均落在 [0,1]，向量按题内说明解码。将位置乘 (1+4Z)·2√3，倾斜坐标 q=(x−y/√3,2y/√3)。令 f=fract(q)，z=1−fx−fy。z≥0 取重心 (z,fy,fx)，否则取 (−z,1−fy,1−fx)。第四通道为上三角标志 z<0。

## 宿主与输入

第 0 列 XY 编码平面位置 2XY−1，Z 控制图块尺度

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
  "inputs": "第 0 列 XY 编码平面位置 2XY−1，Z 控制图块尺度"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/stochastic-hex-tiling-mikkelsens-adaptation/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

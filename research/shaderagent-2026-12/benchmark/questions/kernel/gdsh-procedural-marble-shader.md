# 双尺度噪声生成大理石纹脉

`kernel/gdsh-procedural-marble-shader` · 数值函数 · calibration

## 需要实现的行为

双层噪声大理石脉纹调色。各输入分量均落在 [0,1]，向量按题内说明解码。按作者的 cos、sin 两层混合。前后相位分别是 Ax·(1+15Az) 与 Ay·(1+15Aw)，纹理权重=clamp(abs(cos(前)+.4sin(后)),0,1)。返回深浅插值 RGB 和权重。

## 宿主与输入

第 0 列 XY 为前后层已采样噪声，ZW 控制各自尺度
第 1 列 RGB 为深色
第 2 列 RGB 为浅色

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
  "inputs": "第 0 列 XY 为前后层已采样噪声，ZW 控制各自尺度\n第 1 列 RGB 为深色\n第 2 列 RGB 为浅色"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/procedural-marble-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

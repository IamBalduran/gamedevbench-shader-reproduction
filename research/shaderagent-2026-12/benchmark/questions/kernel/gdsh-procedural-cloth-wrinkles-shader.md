# 固定衣料表面的动态褶皱法线

`kernel/gdsh-procedural-cloth-wrinkles-shader` · 数值函数 · calibration

## 需要实现的行为

布纹值噪声与纬向褶皱导数。各输入分量均落在 [0,1]，向量按题内说明解码。坐标用 t²(3−2t) 平滑双线性插值计算噪声 n 及 ∂n/∂x。相位=(2+6Z)·x+Wn。返回 n、∂n/∂x、sin(2π相位) 和 cos(2π相位)·(2+6Z+W∂n/∂x)，末通道为除以 2π 的导数。

## 宿主与输入

第 0 列 四个晶格角的噪声按 00、10、01、11 排列
第 1 列 XY 为单元坐标，Z 为褶皱频率比例，W 为噪声扰动权重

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
  "inputs": "第 0 列 四个晶格角的噪声按 00、10、01、11 排列\n第 1 列 XY 为单元坐标，Z 为褶皱频率比例，W 为噪声扰动权重"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/procedural-cloth-wrinkles-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

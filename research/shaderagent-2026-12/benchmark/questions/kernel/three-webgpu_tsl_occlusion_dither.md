# 关卡遮挡物上的有序网点透视

`kernel/three-webgpu_tsl_occlusion_dither` · 数值函数 · test

## 需要实现的行为

遮挡物屏幕空间 Bayer 阈值。各输入分量均落在 [0,1]，向量按题内说明解码。按行使用 4×4 Bayer 矩阵 [0,8,2,10;12,4,14,6;3,11,1,9;15,7,13,5]。覆盖阈值为 (数字+.5)/16。用 smoothstep(W−s,W+s,Z) 求原表面保留率，s=.01+.2Bx。输出阈值、保留率、通过判定及 1−保留率。

## 宿主与输入

第 0 列 XY 为四阶 Bayer 格子位置的归一化坐标，Z 为遮挡距离，W 为透视半径
第 1 列 X 为羽化宽度比例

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
  "inputs": "第 0 列 XY 为四阶 Bayer 格子位置的归一化坐标，Z 为遮挡距离，W 为透视半径\n第 1 列 X 为羽化宽度比例"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_tsl_occlusion_dither.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

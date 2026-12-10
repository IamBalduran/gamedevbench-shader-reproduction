# 二维云高度曲线、差分法线与限色明暗

`kernel/gdsh-pixel-cloud-shader` · 数值函数 · test

## 需要实现的行为

风切变下的云层双尺度采样坐标。各输入分量均落在 [0,1]，向量按题内说明解码。令 p=UV+(Z,0)。一维细节 X 从 p.x 按 Aw 插值至 UV.x；二维细节 XY 从 p 按 Bx 插值至原 UV。将二维坐标取 fract 后量化到 S=8+floor(56By) 的像素中心。返回 fract(一维X)、量化 XY、及二维坐标中实际平移量。

## 宿主与输入

第 0 列 XY 为纹理 UV，Z 为随时间累积的水平风，W 为一维切变
第 1 列 X 为二维切变，Y 为像素网格分辨率比例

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
  "inputs": "第 0 列 XY 为纹理 UV，Z 为随时间累积的水平风，W 为一维切变\n第 1 列 X 为二维切变，Y 为像素网格分辨率比例"
}
```

## 原始工程

[Godot Shaders](https://godotshaders.com/shader/pixel-cloud-shader/)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

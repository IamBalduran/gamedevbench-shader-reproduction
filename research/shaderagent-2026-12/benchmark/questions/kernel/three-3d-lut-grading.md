# 三维 LUT 的半纹素寻址与分级强度

`kernel/three-3d-lut-grading` · 数值函数 · test

## 需要实现的行为

三维 LUT 的中心寻址和强度混合。各输入分量均落在 [0,1]，向量按题内说明解码。边长 S=2+floor(30W)。三个纹理坐标均为 (RGB·(S−1)+0.5)/S。返回纹理坐标 XYZ 和校正结果按 Rec.709 加权的亮度。

## 宿主与输入

第 0 列 RGB 是待校正颜色，W 控制 LUT 边长
第 1 列 RGB 是在该点查表得到的颜色，W 是混合强度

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
  "inputs": "第 0 列 RGB 是待校正颜色，W 控制 LUT 边长\n第 1 列 RGB 是在该点查表得到的颜色，W 是混合强度"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_postprocessing_3dlut.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

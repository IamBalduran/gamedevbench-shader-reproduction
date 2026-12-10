# 粗糙平面反射的分级模糊

`kernel/three-webgpu_reflection_roughness` · 数值函数 · test

## 需要实现的行为

平面反射金字塔的连续粗糙度选择。各输入分量均落在 [0,1]，向量按题内说明解码。最高层 M=1+floor(7Bw)。连续层级 ℓ=M·粗糙度²，使用 ℓ 的小数线性插值相邻两层 RGB。返回颜色和 ℓ。在整数层没有跨层混合。

## 宿主与输入

第 0 列 RGB 是低一级反射颜色，W 是粗糙度
第 1 列 RGB 是高一级反射颜色，W 是最高层级比例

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
  "inputs": "第 0 列 RGB 是低一级反射颜色，W 是粗糙度\n第 1 列 RGB 是高一级反射颜色，W 是最高层级比例"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_reflection_roughness.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

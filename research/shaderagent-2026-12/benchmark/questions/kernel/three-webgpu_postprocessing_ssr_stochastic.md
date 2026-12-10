# 粗糙屏幕反射的命中点重投影与降噪

`kernel/three-webgpu_postprocessing_ssr_stochastic` · 数值函数 · test

## 需要实现的行为

随机反射的历史钳制与重投影可信度。各输入分量均落在 [0,1]，向量按题内说明解码。每通道先排序两个邻域端点并约束历史反射。设 Δ=abs(当前深度−历史深度)，历史权重=(0.6+0.35·粗糙度)·max(0,1−Δ/0.15)。返回混合 RGB 及历史权重。

## 宿主与输入

第 0 列 RGB 是本帧反射，W 为当前深度
第 1 列 RGB 为历史反射，W 为重投影深度
第 2 列 RGB 为邻域颜色最小值候选
第 3 列 RGB 为邻域颜色最大值候选，W 为粗糙度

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
  "inputs": "第 0 列 RGB 是本帧反射，W 为当前深度\n第 1 列 RGB 为历史反射，W 为重投影深度\n第 2 列 RGB 为邻域颜色最小值候选\n第 3 列 RGB 为邻域颜色最大值候选，W 为粗糙度"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_postprocessing_ssr_stochastic.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

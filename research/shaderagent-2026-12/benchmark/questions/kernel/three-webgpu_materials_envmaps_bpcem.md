# 局部盒投影纠正室内环境反射的视差

`kernel/three-webgpu_materials_envmaps_bpcem` · 数值函数 · test

## 需要实现的行为

室内探针反射的盒投影视差修正。各输入分量均落在 [0,1]，向量按题内说明解码。沿方向与单位盒六个平面求最近的非负出盒距离。每个近零分量忽略，零方向取 +Z。将交点相对探针中心单位化，并返回 XYZ 以及射线距离。

## 宿主与输入

第 0 列 XYZ 为单位盒内的着色点
第 1 列 XYZ 解码为出射方向 2XYZ−1
第 2 列 XYZ 为盒内探针中心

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
  "inputs": "第 0 列 XYZ 为单位盒内的着色点\n第 1 列 XYZ 解码为出射方向 2XYZ−1\n第 2 列 XYZ 为盒内探针中心"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_materials_envmaps_bpcem.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

# 按倾角与方位采样 IES 实测配光

`kernel/three-ies-photometric` · 数值函数 · test

## 需要实现的行为

IES 配光角域的双线性读取。各输入分量均落在 [0,1]，向量按题内说明解码。方向归一化，对零方向取 +Z。θ=acos(z)/π，φ=fract(atan2(y,x)/(2π)+1)，极点 φ=0。以 φ、θ 为小表的插值坐标。返回 θ、φ、插值坎德拉以及乘强度后的输出。

## 宿主与输入

第 0 列 XYZ 编码光源局部方向 2XYZ−1，W 是强度
第 1 列 RGBA 按 00、10、01、11 存放相邻坎德拉样本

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
  "inputs": "第 0 列 XYZ 编码光源局部方向 2XYZ−1，W 是强度\n第 1 列 RGBA 按 00、10、01、11 存放相邻坎德拉样本"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_lights_ies_spotlight.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

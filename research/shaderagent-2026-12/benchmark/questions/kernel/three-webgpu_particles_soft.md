# 场景深度与粒子深度差驱动透明度

`kernel/three-webgpu_particles_soft` · 数值函数 · test

## 需要实现的行为

视空间深度差下的软粒子遮挡。各输入分量均落在 [0,1]，向量按题内说明解码。使用线性正深度，d=scene−particle；比例 t=clamp(d/max(0.02,softDistance),0,1)。软模式权重 t^(1+5·对比度)，硬模式使用 d>0 的指示函数，B.y≥0.5 取软模式。输出 d、t、权重和最终 alpha。

## 宿主与输入

第 0 列 X 为场景深度，Y 为粒子深度，Z 为软距离，W 为粒子不透明度
第 1 列 X 控制对比度，Y 控制软硬切换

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
  "inputs": "第 0 列 X 为场景深度，Y 为粒子深度，Z 为软距离，W 为粒子不透明度\n第 1 列 X 控制对比度，Y 控制软硬切换"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_particles_soft.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

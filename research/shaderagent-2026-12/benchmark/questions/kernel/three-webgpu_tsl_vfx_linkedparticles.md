# 用速度缓存定向实例并连接粒子

`kernel/three-webgpu_tsl_vfx_linkedparticles` · 数值函数 · test

## 需要实现的行为

两个粒子间的相机朝向连线四边形。各输入分量均落在 [0,1]，向量按题内说明解码。沿线段插值得轴心 P，令侧轴为 normalize(cross(终−起，观察点−P))。退化侧轴取零。横向偏移为 (2Cw−1)·.1Aw。输出世界坐标和线段长度。

## 宿主与输入

第 0 列 XYZ 是粒子起点，W 为线宽
第 1 列 XYZ 是粒子终点，W 为片段沿程位置
第 2 列 XYZ 为观察点，W 为横向位置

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
  "inputs": "第 0 列 XYZ 是粒子起点，W 为线宽\n第 1 列 XYZ 是粒子终点，W 为片段沿程位置\n第 2 列 XYZ 为观察点，W 为横向位置"
}
```

## 原始工程

[GitHub](https://threejs.org/examples/webgpu_tsl_vfx_linkedparticles.html)

## 文件

评测所需文件已随参赛包和裁判包分发。

[评测说明](../../README.md)

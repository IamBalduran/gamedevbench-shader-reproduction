# 半球可见方向与弯曲法线

`native-test/st-dtsfzS` · 原生函数迁移题 · test

## 需要实现的行为

在原场景的命中点恢复表面法线，同时计算弯曲法线和环境可见度。出射半球上的各方向按可行进距离加权；封闭位置的可见度较低，可向外行进的方向改变环境采样方向。

## 宿主与输入

float map(vec3) 是宿主的 SDF。对三个轴分别用步长 0.005 的后向有限差分求单位 n；以相同步长沿 n 偏移发射点。basis(n,out tangent,out bitangent) 生成单位基。使用 sphericalFibonacci(float(j),32.0) 的前 16 个方向，按 tangent、bitangent、n 的局部轴变换到世界空间。每方向从 t=0.025 起最多作 16 次查询，每次先加有符号场值，再在绝对值小于 0.005 时停止。累积各世界方向乘最终 t，bent 取合向量的单位方向；ao=1−exp(−合向量长度/(16×AO_FACTOR))，退化时允许稳定回退。宿主供应器物、图案、曝光和环境贴图。

## 提交接口

```text
void normalBentAO(vec3 p, out vec3 n, out vec3 bent, out float ao)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "在原场景的命中点恢复表面法线，同时计算弯曲法线和环境可见度。出射半球上的各方向按可行进距离加权；封闭位置的可见度较低，可向外行进的方向改变环境采样方向。",
  "context": "float map(vec3) 是宿主的 SDF。对三个轴分别用步长 0.005 的后向有限差分求单位 n；以相同步长沿 n 偏移发射点。basis(n,out tangent,out bitangent) 生成单位基。使用 sphericalFibonacci(float(j),32.0) 的前 16 个方向，按 tangent、bitangent、n 的局部轴变换到世界空间。每方向从 t=0.025 起最多作 16 次查询，每次先加有符号场值，再在绝对值小于 0.005 时停止。累积各世界方向乘最终 t，bent 取合向量的单位方向；ao=1−exp(−合向量长度/(16×AO_FACTOR))，退化时允许稳定回退。宿主供应器物、图案、曝光和环境贴图。",
  "callSites": [
    "normalBentAO(p, n,bent,ao);"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/dtsfzS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

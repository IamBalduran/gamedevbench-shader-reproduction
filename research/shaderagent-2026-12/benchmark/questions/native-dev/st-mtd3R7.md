# 用法线和深度缓冲估计 SSAO

`native-dev/st-mtd3R7` · 原生函数开发题 · development

## 需要实现的行为

在可见表面法线半球分布采样点，把它们投影回深度图，与邻近像素深度比较并抑制不相干的远处遮挡，输出 0..1 的可见度。平坦处应亮，箱体交界和接地处暗。

## 宿主与输入

深度以相机原点的欧氏距离编码。pos 为表面点相对相机的世界坐标，n 为世界空间单位法线，dir0/right/up 构成相机基。投影竖向焦距为 1，x 计及 iResolution.x/iResolution.y。iChannel0 是 RGB 世界法线 + A 径向深度，vec3 sampleVec(vec3 n,float radius) 返回一个已随机化的半球位移。max_sample=16，radius=0.65 个世界单位，可使用 0.01 深度偏移。背景和盒体由宿主固定；输出只影响遮蔽亮度。

## 提交接口

```text
float skillVisibility(vec3 pos, vec3 n, float depth, vec3 dir0, vec3 right, vec3 up, float radius, int max_sample)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "在可见表面法线半球分布采样点，把它们投影回深度图，与邻近像素深度比较并抑制不相干的远处遮挡，输出 0..1 的可见度。平坦处应亮，箱体交界和接地处暗。",
  "context": "深度以相机原点的欧氏距离编码。pos 为表面点相对相机的世界坐标，n 为世界空间单位法线，dir0/right/up 构成相机基。投影竖向焦距为 1，x 计及 iResolution.x/iResolution.y。iChannel0 是 RGB 世界法线 + A 径向深度，vec3 sampleVec(vec3 n,float radius) 返回一个已随机化的半球位移。max_sample=16，radius=0.65 个世界单位，可使用 0.01 深度偏移。背景和盒体由宿主固定；输出只影响遮蔽亮度。",
  "callSites": [
    "float ao = skillVisibility(pos,n,depth,dir0,right,up,radius,max_sample);"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/mtd3R7)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

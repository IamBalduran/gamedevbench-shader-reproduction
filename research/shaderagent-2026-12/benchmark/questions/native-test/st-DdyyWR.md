# 录像镜头的径向色差积分

`native-test/st-DdyyWR` · 原生函数迁移题 · test

## 需要实现的行为

以画面中心为原点产生随径向距离增强的色差。红、绿、蓝的径向缩短系数分别是 2、1、0 倍 Strength。沿各自缩放后的坐标向原坐标做均匀积分，输出三通道平均颜色；画面中心三个通道使用相同位置。

## 宿主与输入

tex 为已完成的原片，uv 为归一化屏幕坐标。中心 (0.5,0.5)，径向距离按中心化 UV 的欧氏长度计算。已有浮点常量 Samples=4 和 Strength=0.02。用 i/Samples（i 从 0 至 Samples−1）在偏移端与原坐标间插值。使用 texture 的对应颜色通道。其他模拟录像滤镜由固定后续阶段完成。

## 提交接口

```text
vec3 chromatic_aberration(in sampler2D tex, in vec2 uv)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "以画面中心为原点产生随径向距离增强的色差。红、绿、蓝的径向缩短系数分别是 2、1、0 倍 Strength。沿各自缩放后的坐标向原坐标做均匀积分，输出三通道平均颜色；画面中心三个通道使用相同位置。",
  "context": "tex 为已完成的原片，uv 为归一化屏幕坐标。中心 (0.5,0.5)，径向距离按中心化 UV 的欧氏长度计算。已有浮点常量 Samples=4 和 Strength=0.02。用 i/Samples（i 从 0 至 Samples−1）在偏移端与原坐标间插值。使用 texture 的对应颜色通道。其他模拟录像滤镜由固定后续阶段完成。",
  "callSites": [
    "vec3 abbr = chromatic_aberration(iChannel0, uv);"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/DdyyWR)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

# 大象白模上的双平面纹理映射

`native-dev/st-3ddfDj` · 原生函数开发题 · development

## 需要实现的行为

在给定的原作大象表面实现双平面纹理投影。按单位法线的绝对分量选择主轴和次轴，只对这两个平面各采样一次。投影方向按 X→yz、Y→zx、Z→xy。对纹理坐标和两个屏幕导数做相同的投影，以 textureGrad 保留 mip 过滤。混合权重由两个轴分量与体对角线方向分量 1/√3 的距离决定；从该阈值到 1 线性增加，归一化后混色。为并列方向和零权重给出稳定结果。gShowWeights 在 0 和 1 之间变化，对每个投影的 RGB 从纹理色过渡到代表法线轴的红、绿、蓝，alpha 使用采样所得值。

## 宿主与输入

原作 Common.glsl 已提供大象、象牙和地面的距离场、射线求交、法线、相机与遮蔽。宿主用同一个函数先后采样两张不同尺度的原始纹理。sam 是 repeat+mipmap 的采样器，p 是已缩放的位置，n 是单位表面法线，dpdx、dpdy 是对应 p 的像素导数。gShowWeights 是已声明的全局 float。只补这个函数；材质组合、曝光、镜头运动与光照都已接好。

## 提交接口

```text
vec4 biplanar( sampler2D sam, in vec3 p, in vec3 n, vec3 dpdx, vec3 dpdy )
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "在给定的原作大象表面实现双平面纹理投影。按单位法线的绝对分量选择主轴和次轴，只对这两个平面各采样一次。投影方向按 X→yz、Y→zx、Z→xy。对纹理坐标和两个屏幕导数做相同的投影，以 textureGrad 保留 mip 过滤。混合权重由两个轴分量与体对角线方向分量 1/√3 的距离决定；从该阈值到 1 线性增加，归一化后混色。为并列方向和零权重给出稳定结果。gShowWeights 在 0 和 1 之间变化，对每个投影的 RGB 从纹理色过渡到代表法线轴的红、绿、蓝，alpha 使用采样所得值。",
  "context": "原作 Common.glsl 已提供大象、象牙和地面的距离场、射线求交、法线、相机与遮蔽。宿主用同一个函数先后采样两张不同尺度的原始纹理。sam 是 repeat+mipmap 的采样器，p 是已缩放的位置，n 是单位表面法线，dpdx、dpdy 是对应 p 的像素导数。gShowWeights 是已声明的全局 float。只补这个函数；材质组合、曝光、镜头运动与光照都已接好。",
  "callSites": [
    "vec3 te1 =     biplanar(  iChannel0, 0.15*pos, nor, 0.15*dposdx, 0.15*dposdy ).xyz;",
    "te1 *= 0.2+0.8*biplanar(  iChannel1,      pos, nor,      dposdx,      dposdy ).xyz;"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3ddfDj)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

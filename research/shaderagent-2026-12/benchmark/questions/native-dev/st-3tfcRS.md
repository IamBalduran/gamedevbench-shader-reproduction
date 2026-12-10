# 玻璃与液体界面的折射及全内反射

`native-dev/st-3tfcRS` · 原生函数开发题 · development

## 需要实现的行为

根据 Snell 定律计算法线朝向来光一侧的两种介质间的出射方向。当不存在透射解时返回全内反射方向。在掠射和临界角附近保持有限结果。

## 宿主与输入

I 是指向界面的单位入射方向，N 是单位界面法线，eta=n_incident/n_transmitted。返回单位方向。宿主已提供玻璃杯、液面几何、所有界面的光线求交、材质、环境立方体与相机。该函数会用于空气/玻璃和空气/水的正反两个方向。GLSL 内置 refract、reflect 等可用。

## 提交接口

```text
vec3 refractFix(vec3 I, vec3 N, float eta)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "根据 Snell 定律计算法线朝向来光一侧的两种介质间的出射方向。当不存在透射解时返回全内反射方向。在掠射和临界角附近保持有限结果。",
  "context": "I 是指向界面的单位入射方向，N 是单位界面法线，eta=n_incident/n_transmitted。返回单位方向。宿主已提供玻璃杯、液面几何、所有界面的光线求交、材质、环境立方体与相机。该函数会用于空气/玻璃和空气/水的正反两个方向。GLSL 内置 refract、reflect 等可用。",
  "callSites": [
    "nvRayCur = refractFix(nvRayCur, nvGlass, IR_AIR/IR_GLASS);",
    "nvRayCur = refractFix(nvRayCur, nvWater, IR_AIR/IR_WATER);",
    "nvRayCur = refractFix(nvRayCur, nvGlassInv, IR_GLASS/IR_AIR);",
    "nvRayCur = refractFix(nvRayCur, nvWaterInv, IR_WATER/IR_AIR);"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/3tfcRS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

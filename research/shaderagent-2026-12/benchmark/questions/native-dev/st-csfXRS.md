# 定向、随机化的各向异性微表面

`native-dev/st-csfXRS` · 原生函数开发题 · development

## 需要实现的行为

在当前交点建立用于微表面采样的局部高度场。让它沿切线定向，两个切向维度分别按指定光滑度伸展，保持高度方向尺度。用屏幕空间蓝噪声为每像素随机偏移纹理坐标，使时间累积逐步收敛。

## 宿主与输入

struct HeightPlane { mat4 localToWorld; vec2 uvOffset; }; Ray{vec3 origin,direction;}，Hit{float distance;vec3 normal;}。可调用 vec3 getPoint(Ray,Hit)、quaternion LookRotation(vec3 forward,vec3 up)、mat4 TRS(vec3 translation,quaternion rotation,vec3 scale)、vec4 sampleBlueNoise(sampler2D tex,vec2 pixel,inout uint state)。蓝噪声位于 iChannel3。局部 Z 为法线，切向尺度由 anisoSmoothness 给出。相机、物体、微表面的交点与遮蔽、固定 BRDF 和时域累积由宿主实现。

## 提交接口

```text
HeightPlane getMicrofacetSurface(in Ray ray, in Hit hit, vec3 tangent, vec2 anisoSmoothness, vec2 fragCoord, inout uint rngState)
```

## 评分

满分 100。对十六个评测帧累积 RGB 误差，相对去掉考点的中性工程计算恢复比例；编译失败计零。

## 输入约束与工程细节

```json
{
  "brief": "在当前交点建立用于微表面采样的局部高度场。让它沿切线定向，两个切向维度分别按指定光滑度伸展，保持高度方向尺度。用屏幕空间蓝噪声为每像素随机偏移纹理坐标，使时间累积逐步收敛。",
  "context": "struct HeightPlane { mat4 localToWorld; vec2 uvOffset; }; Ray{vec3 origin,direction;}，Hit{float distance;vec3 normal;}。可调用 vec3 getPoint(Ray,Hit)、quaternion LookRotation(vec3 forward,vec3 up)、mat4 TRS(vec3 translation,quaternion rotation,vec3 scale)、vec4 sampleBlueNoise(sampler2D tex,vec2 pixel,inout uint state)。蓝噪声位于 iChannel3。局部 Z 为法线，切向尺度由 anisoSmoothness 给出。相机、物体、微表面的交点与遮蔽、固定 BRDF 和时域累积由宿主实现。",
  "callSites": [
    "HeightPlane mfSurf = getMicrofacetSurface(r, sceneHit, vec3(0,1,-1), anisotropicSmoothness, fragCoord, rngState);"
  ]
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/csfXRS)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

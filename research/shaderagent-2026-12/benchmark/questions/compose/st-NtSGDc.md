# Refractive Accumulation

`compose/st-NtSGDc` · 从空图实现完整场景 · test

## 需要实现的行为

对透明体的距离场追踪光线路径，计算入射、折射、内部路径和出射方向，并累计不同采样对亮线的贡献。将跨帧能量转成可见画面，保持透明物轮廓、聚焦线及外围暗区。

## 宿主与输入

自行提交 scene.json 和全部着色器；题目提供媒体、公开参考帧与空图。

## 提交接口

```text
GLSL ES 3.00, mainImage(out vec4,in vec2), user-provided full-screen vertex shader
```

## 评分

在四组画幅、时钟和交互条件下重放历史，比较最终帧和适用的阶段输出。各检查点评分见校准文件。

## 输入约束与工程细节

```json
{
  "requirements": {
    "inputABI": "GLSL ES 3.00, mainImage(out vec4,in vec2), user-provided full-screen vertex shader",
    "numberOfReferenceBuffers": 1,
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "黑底中一束蓝金色光从透明多面体中穿行并折射向外。边界、交点高光和离开透明体后的色散须彼此衔接。",
  "mechanism": "对透明体的距离场追踪光线路径，计算入射、折射、内部路径和出射方向，并累计不同采样对亮线的贡献。将跨帧能量转成可见画面，保持透明物轮廓、聚焦线及外围暗区。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/NtSGDc)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

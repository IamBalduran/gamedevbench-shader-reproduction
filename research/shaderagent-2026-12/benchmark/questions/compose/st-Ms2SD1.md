# Seascape

`compose/st-Ms2SD1` · 从空图实现完整场景 · test

## 需要实现的行为

从离海面约 3.5 的移动相机发射透视光线，基础焦距 2.0。使用三层 sea octave 在有界区间内以至多八步求交，五层高频波面估计视距相关法线。组合天空反射、海色 (0,0.09,0.18)、浪峰衰减与 normalize(0,1,0.8) 方向的高光，输出天空、远浪和近海。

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
    "numberOfReferenceBuffers": 0,
    "usesCommonInReference": false,
    "submission": "scene.json plus every referenced .glsl; 0–4 floating RGBA32F buffers, Image RGBA8; design all connections and feedback",
    "inputMedia": {}
  },
  "appearance": "相机贴近开阔海面。视线上半部为渐亮天空，远浪融入地平线；前景可辨深青蓝的波谷、浅色浪脊和细窄的镜面反光。",
  "mechanism": "从离海面约 3.5 的移动相机发射透视光线，基础焦距 2.0。使用三层 sea octave 在有界区间内以至多八步求交，五层高频波面估计视距相关法线。组合天空反射、海色 (0,0.09,0.18)、浪峰衰减与 normalize(0,1,0.8) 方向的高光，输出天空、远浪和近海。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/Ms2SD1)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

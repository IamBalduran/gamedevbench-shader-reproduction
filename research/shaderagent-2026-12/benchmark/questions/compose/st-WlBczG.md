# Hyperbolic Poincare Tiling

`compose/st-WlBczG` · 从空图实现完整场景 · test

## 需要实现的行为

初始化双曲基本域，利用圆反演及平面反射把圆盘内像素折叠回基本区域。保持相邻域的镜像关系，为边缘逐渐收缩的星形与多边形着色，并响应原鼠标反演。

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
  "appearance": "紫黑背景上一个圆形 Poincaré 圆盘镶满彩色星形和多边形花纹，图案在圆盘边缘急剧缩小，圆盘外维持暗色。",
  "mechanism": "初始化双曲基本域，利用圆反演及平面反射把圆盘内像素折叠回基本区域。保持相邻域的镜像关系，为边缘逐渐收缩的星形与多边形着色，并响应原鼠标反演。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/WlBczG)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)

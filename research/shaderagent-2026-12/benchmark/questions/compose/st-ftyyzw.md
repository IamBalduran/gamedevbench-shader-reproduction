# Auroras with bokeh blur

`compose/st-ftyyzw` · 从空图实现完整场景 · development

## 需要实现的行为

沿相机方向采样多层噪声，生成天空中的极光帘、星点及水面的反射，保存完整场景颜色。用场景颜色与像素亮度决定散焦样本的权重，输出轻微虚化但保留亮点的最终图像。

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
  "appearance": "夜空呈绿青色的竖向极光帘，明暗色带沿水平方向起伏；地平线较暗，下半部是颜色更弱、更模糊的水面倒影。",
  "mechanism": "沿相机方向采样多层噪声，生成天空中的极光帘、星点及水面的反射，保存完整场景颜色。用场景颜色与像素亮度决定散焦样本的权重，输出轻微虚化但保留亮点的最终图像。"
}
```

## 原始工程

[Shadertoy](https://www.shadertoy.com/view/ftyyzw)

## 文件

此题有额外的本地依赖。两个压缩包提供可分发文件。原始工作区持有者可按缺件清单恢复其余文件。

[评测说明](../../README.md)
